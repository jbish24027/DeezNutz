#pragma once

// Authoria addition: a small always-on overlay that shows each tracked follower's needs.
// Rebuilt from scratch (the earlier "Hans Edit" overlay shipped only as a debug binary and crashed
// while building a std::locale every frame). Nothing in the draw path here touches a locale, a
// stream or std::format - only fixed-size buffers and the menu framework's draw list.
namespace Hud
{
	void Register();
}
