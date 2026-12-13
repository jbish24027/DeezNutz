#include "Hud.h"

#include "Followers.h"
#include "Settings.h"
#include "SunHelm.h"

#include "SKSEMenuFramework.h"

namespace
{
	namespace ig = ImGuiMCP;
	namespace dl = ImGuiMCP::ImDrawListManager;

	constexpr float kPi = 3.14159265f;
	constexpr float kBaseIcon = 40.0f;  // icon box in pixels at hudIconScale 1.0
	constexpr int   kNeeds = 4;

	// What one panel shows. Plain data, copied out of the game at most twice a second so the draw
	// callback itself never takes the follower lock or reads a global more often than that.
	struct Row
	{
		char  name[48]{};
		float fraction[kNeeds]{};  // 0..1 of the need's maximum
		int   stage[kNeeds]{};
		bool  shown[kNeeds]{};
	};

	std::array<Row, Settings::kMaxSlots> g_rows{};
	int                                  g_rowCount{ 0 };
	bool                                 g_visible{ false };
	std::chrono::steady_clock::time_point g_nextRefresh{};

	ig::ImU32 ToColor(const std::array<float, 4>& a_color, float a_alphaScale = 1.0f)
	{
		return ig::ColorConvertFloat4ToU32(
			ig::ImVec4(a_color[0], a_color[1], a_color[2], std::clamp(a_color[3] * a_alphaScale, 0.0f, 1.0f)));
	}

	bool MenuOpen(std::string_view a_name)
	{
		const auto ui = RE::UI::GetSingleton();
		return ui && ui->IsMenuOpen(a_name);
	}

	void CopyName(Row& a_row, const std::string& a_name)
	{
		const auto count = std::min(a_name.size(), sizeof(a_row.name) - 1);
		std::memcpy(a_row.name, a_name.data(), count);
		a_row.name[count] = '\0';
	}

	// Position in the user's preferred order, or a large number when the follower isn't listed.
	std::size_t OrderOf(const std::vector<std::string>& a_order, const std::string& a_name)
	{
		for (std::size_t i = 0; i < a_order.size(); ++i) {
			if (a_order[i] == a_name) {
				return i;
			}
		}
		return a_order.size();
	}

	void Refresh()
	{
		const auto& settings = Settings::Get();

		g_rowCount = 0;
		g_visible = false;

		if (!settings.enabled || !settings.hudEnabled || !Followers::IsGameReady() || !SunHelm::IsAvailable()) {
			return;
		}

		const auto ui = RE::UI::GetSingleton();
		if (!ui || ui->GameIsPaused() || MenuOpen(RE::MainMenu::MENU_NAME) || MenuOpen(RE::LoadingMenu::MENU_NAME) ||
			MenuOpen(RE::FaderMenu::MENU_NAME) || MenuOpen(RE::MapMenu::MENU_NAME) ||
			MenuOpen(RE::RaceSexMenu::MENU_NAME)) {
			return;
		}

		auto followers = Followers::Snapshot();
		std::erase_if(followers, [](const Followers::State& a_state) { return !a_state.active; });
		if (followers.empty()) {
			return;
		}

		std::stable_sort(followers.begin(), followers.end(),
			[&](const Followers::State& a_left, const Followers::State& a_right) {
				return OrderOf(settings.hudFollowerOrder, a_left.name) < OrderOf(settings.hudFollowerOrder, a_right.name);
			});

		const bool show[kNeeds]{
			settings.trackHunger && SunHelm::IsNeedEnabled(SunHelm::Need::kHunger),
			settings.trackThirst && SunHelm::IsNeedEnabled(SunHelm::Need::kThirst),
			settings.mirrorFatigue && SunHelm::IsNeedEnabled(SunHelm::Need::kFatigue),
			settings.mirrorCold && SunHelm::IsNeedEnabled(SunHelm::Need::kCold)
		};

		// Fatigue and cold are the player's own, the same for every follower (that is how the mod
		// itself treats them), so they are read once.
		const float playerFatigue = show[2] ? SunHelm::PlayerLevel(SunHelm::Need::kFatigue) : 0.0f;
		const float playerCold = show[3] ? SunHelm::PlayerLevel(SunHelm::Need::kCold) : 0.0f;

		for (const auto& follower : followers) {
			if (g_rowCount >= static_cast<int>(g_rows.size())) {
				break;
			}
			auto& row = g_rows[static_cast<std::size_t>(g_rowCount++)];
			CopyName(row, follower.name);

			const float level[kNeeds]{ follower.hunger, follower.thirst, playerFatigue, playerCold };
			for (int i = 0; i < kNeeds; ++i) {
				const auto need = SunHelm::kAllNeeds[static_cast<std::size_t>(i)];
				const auto max = SunHelm::MaxLevel(need);
				row.shown[i] = show[i];
				row.stage[i] = SunHelm::StageOf(need, level[i]);
				row.fraction[i] = max > 0.0f ? std::clamp(level[i] / max, 0.0f, 1.0f) : 0.0f;
			}
		}

		g_visible = g_rowCount > 0;
	}

	// --- icons -------------------------------------------------------------------------------
	// All four are drawn from primitives inside a square of side `s` whose top-left is `p`, so no
	// texture or font glyph is needed.

	void DrawApple(ig::ImDrawList* a_list, ig::ImVec2 p, float s, ig::ImU32 a_color)
	{
		const float r = s * 0.30f;
		dl::AddCircleFilled(a_list, ig::ImVec2(p.x + s * 0.38f, p.y + s * 0.60f), r, a_color, 16);
		dl::AddCircleFilled(a_list, ig::ImVec2(p.x + s * 0.62f, p.y + s * 0.60f), r, a_color, 16);
		dl::AddLine(a_list, ig::ImVec2(p.x + s * 0.50f, p.y + s * 0.34f), ig::ImVec2(p.x + s * 0.58f, p.y + s * 0.14f),
			a_color, std::max(1.0f, s * 0.08f));
	}

	void DrawDrop(ig::ImDrawList* a_list, ig::ImVec2 p, float s, ig::ImU32 a_color)
	{
		const float r = s * 0.28f;
		const ig::ImVec2 centre(p.x + s * 0.50f, p.y + s * 0.62f);
		dl::AddCircleFilled(a_list, centre, r, a_color, 18);
		dl::AddTriangleFilled(a_list, ig::ImVec2(p.x + s * 0.50f, p.y + s * 0.10f),
			ig::ImVec2(centre.x - r * 0.94f, centre.y - r * 0.34f), ig::ImVec2(centre.x + r * 0.94f, centre.y - r * 0.34f),
			a_color);
	}

	void DrawMoon(ig::ImDrawList* a_list, ig::ImVec2 p, float s, ig::ImU32 a_color)
	{
		// A crescent is the part of one disc not covered by an equal disc shifted to the right.
		// Both arcs run tip to tip, so slicing between matching points gives thin convex quads.
		const float      radius = s * 0.38f;
		const float      shift = radius * 0.78f;
		const ig::ImVec2 outer(p.x + s * 0.44f, p.y + s * 0.50f);
		const ig::ImVec2 inner(outer.x + shift, outer.y);
		const float      tip = std::acos((shift * 0.5f) / radius);

		constexpr int kSteps = 14;
		ig::ImVec2    previousOuter{};
		ig::ImVec2    previousInner{};
		for (int i = 0; i <= kSteps; ++i) {
			const float t = static_cast<float>(i) / kSteps;
			const float a = tip + (2.0f * kPi - 2.0f * tip) * t;
			const float b = (kPi - tip) + (2.0f * tip) * t;
			const ig::ImVec2 onOuter(outer.x + std::cos(a) * radius, outer.y + std::sin(a) * radius);
			const ig::ImVec2 onInner(inner.x + std::cos(b) * radius, inner.y + std::sin(b) * radius);
			if (i > 0) {
				const ig::ImVec2 quad[4]{ previousOuter, onOuter, onInner, previousInner };
				dl::AddConvexPolyFilled(a_list, quad, 4, a_color);
			}
			previousOuter = onOuter;
			previousInner = onInner;
		}
	}
	void DrawSnowflake(ig::ImDrawList* a_list, ig::ImVec2 p, float s, ig::ImU32 a_color)
	{
		const ig::ImVec2 centre(p.x + s * 0.50f, p.y + s * 0.50f);
		const float      arm = s * 0.40f;
		const float      thickness = std::max(1.0f, s * 0.08f);
		for (int i = 0; i < 3; ++i) {
			const float a = kPi / 2.0f + static_cast<float>(i) * (kPi / 3.0f);
			const float dx = std::cos(a) * arm;
			const float dy = std::sin(a) * arm;
			dl::AddLine(a_list, ig::ImVec2(centre.x - dx, centre.y - dy), ig::ImVec2(centre.x + dx, centre.y + dy), a_color,
				thickness);
			// small barbs two thirds of the way out on both ends
			for (const float sign : { -1.0f, 1.0f }) {
				const ig::ImVec2 base(centre.x + dx * 0.62f * sign, centre.y + dy * 0.62f * sign);
				for (const float turn : { -0.75f, 0.75f }) {
					const float b = a + (sign > 0.0f ? 0.0f : kPi) + turn;
					dl::AddLine(a_list, base,
						ig::ImVec2(base.x + std::cos(b) * arm * 0.30f, base.y + std::sin(b) * arm * 0.30f), a_color,
						thickness * 0.8f);
				}
			}
		}
	}

	void DrawIcon(ig::ImDrawList* a_list, int a_need, ig::ImVec2 p, float s, ig::ImU32 a_color)
	{
		switch (a_need) {
		case 0:
			DrawApple(a_list, p, s, a_color);
			break;
		case 1:
			DrawDrop(a_list, p, s, a_color);
			break;
		case 2:
			DrawMoon(a_list, p, s, a_color);
			break;
		default:
			DrawSnowflake(a_list, p, s, a_color);
			break;
		}
	}

	void __stdcall Render()
	{
		const auto now = std::chrono::steady_clock::now();
		if (now >= g_nextRefresh) {
			g_nextRefresh = now + std::chrono::milliseconds(500);
			Refresh();
		}
		if (!g_visible) {
			return;
		}

		const auto io = ig::GetIO();
		const auto list = ig::GetBackgroundDrawList();
		if (!io || !list) {
			return;
		}

		const auto& settings = Settings::Get();
		const std::array<float, 4>* needColor[kNeeds]{ &settings.hudColorHunger, &settings.hudColorThirst,
			&settings.hudColorFatigue, &settings.hudColorCold };

		const float icon = kBaseIcon * std::clamp(settings.hudIconScale, 0.2f, 4.0f);
		const float gap = std::max(0.0f, settings.hudNeedSpacing);
		const float pad = std::max(3.0f, icon * 0.22f);
		const float barHeight = std::max(2.0f, icon * 0.10f);
		const float barGap = std::max(1.0f, icon * 0.08f);
		const auto  font = ig::GetFont();
		const float fontSize = std::max(10.0f, icon * 0.62f);
		const float nameHeight = settings.hudShowName ? fontSize + barGap * 2.0f : 0.0f;

		int shownNeeds = 0;
		for (int i = 0; i < kNeeds; ++i) {
			shownNeeds += g_rows[0].shown[i] ? 1 : 0;
		}
		if (shownNeeds == 0) {
			return;
		}

		const bool  horizontal = settings.hudNeedsHorizontal;
		const float cell = icon + barGap + barHeight;
		const float needsWidth = horizontal ? shownNeeds * icon + (shownNeeds - 1) * gap : icon;
		const float needsHeight = horizontal ? cell : shownNeeds * cell + (shownNeeds - 1) * gap;
		const float panelWidth = needsWidth + pad * 2.0f;
		const float panelHeight = nameHeight + needsHeight + pad * 2.0f;
		const float followerGap = std::max(0.0f, settings.hudFollowerSpacing);

		const auto background = ToColor(settings.hudBackgroundColor);
		const auto border = ToColor(settings.hudBorderColor);
		const auto textColor = ig::ColorConvertFloat4ToU32(ig::ImVec4(1.0f, 1.0f, 1.0f, 0.92f));
		const auto barBack = ig::ColorConvertFloat4ToU32(ig::ImVec4(1.0f, 1.0f, 1.0f, 0.14f));
		const auto warn = ig::ColorConvertFloat4ToU32(ig::ImVec4(0.95f, 0.30f, 0.22f, 1.0f));

		ig::ImVec2 origin(io->DisplaySize.x * std::clamp(settings.hudAnchorX, 0.0f, 1.0f),
			io->DisplaySize.y * std::clamp(settings.hudAnchorY, 0.0f, 1.0f));

		for (int r = 0; r < g_rowCount; ++r) {
			const auto& row = g_rows[static_cast<std::size_t>(r)];
			const ig::ImVec2 min = origin;
			const ig::ImVec2 max(min.x + panelWidth, min.y + panelHeight);

			dl::AddRectFilled(list, min, max, background, 3.0f, 0);
			if (settings.hudBorderColor[3] > 0.0f) {
				dl::AddRect(list, min, max, border, 3.0f, 0, 1.0f);
			}

			if (settings.hudShowName && font) {
				// Width is estimated from the font size rather than measured: measuring needs the
				// active window's font state, and an estimate is plenty for left/centre/right.
				const float textWidth = std::min(panelWidth - pad * 2.0f,
					static_cast<float>(std::strlen(row.name)) * fontSize * 0.50f);
				float x = min.x + pad;
				if (settings.hudNameAlign == 1) {
					x = min.x + (panelWidth - textWidth) * 0.5f;
				} else if (settings.hudNameAlign == 2) {
					x = max.x - pad - textWidth;
				}
				const ig::ImVec4 clip(min.x + 1.0f, min.y, max.x - 1.0f, max.y);
				dl::AddText(list, font, fontSize, ig::ImVec2(x, min.y + pad * 0.6f), textColor, row.name, nullptr, 0.0f,
					&clip);
			}

			ig::ImVec2 at(min.x + pad, min.y + pad + nameHeight);
			for (int i = 0; i < kNeeds; ++i) {
				if (!row.shown[i]) {
					continue;
				}
				// Fine = dimmed, getting worse = full colour, the worst two stages = warning red bar.
				const float strength = row.stage[i] <= 0 ? 0.55f : 1.0f;
				DrawIcon(list, i, at, icon, ToColor(*needColor[i], strength));

				const ig::ImVec2 barMin(at.x, at.y + icon + barGap);
				const ig::ImVec2 barMax(at.x + icon, barMin.y + barHeight);
				dl::AddRectFilled(list, barMin, barMax, barBack, 1.0f, 0);
				if (row.fraction[i] > 0.01f) {
					dl::AddRectFilled(list, barMin, ig::ImVec2(barMin.x + icon * row.fraction[i], barMax.y),
						row.stage[i] >= 4 ? warn : ToColor(*needColor[i]), 1.0f, 0);
				}

				if (horizontal) {
					at.x += icon + gap;
				} else {
					at.y += cell + gap;
				}
			}

			if (horizontal) {
				origin.y += panelHeight + followerGap;
			} else {
				origin.x += panelWidth + followerGap;
			}
		}
	}
}

void Hud::Register()
{
	if (!SKSEMenuFramework::IsInstalled()) {
		return;
	}
	SKSEMenuFramework::AddHudElement(Render);
	logger::info("Follower HUD overlay registered (Authoria rebuild)");
}
