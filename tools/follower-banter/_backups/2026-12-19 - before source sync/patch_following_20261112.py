"""12 Nov 2026: Serana and Ashe 'following' used vmvar(), which has no Papyrus reader, so both compiled to TRUE
(always counted as in the party). Their follow scripts call SetPlayerTeammate(true/false), so teammate() is the
same test. Gore: also counts while he is a teammate (escort phase after the bear-trap meeting)."""
import json, os, shutil
H = os.path.dirname(os.path.abspath(__file__))
NEW = {"Serana": "teammate(Serana)", "Ashe": "teammate(Ashe)",
       "Gore": "(glob(00B4B8:GORE.esp)==1 & infac(Gore,05C84E:Skyrim.esm)) | teammate(Gore)"}
for rel in ("talk_table.json", os.path.join("spec", "TRIGGERS.json")):
    p = os.path.join(H, rel)
    raw = open(p, encoding="utf-8").read()
    tab = json.loads(raw)
    free = tab.get("free") or tab.get("globals", {}).get("free")
    if free is None:
        print(rel, "has no free table, keys:", list(tab.keys())[:12]); continue
    n = 0
    for who, new in NEW.items():
        old = free[who]["following"]
        if old == new:
            continue
        frag = json.dumps(old, ensure_ascii=False)
        if raw.count(frag) != 1:
            frag = json.dumps(old)
        assert raw.count(frag) == 1, (rel, who, raw.count(frag))
        raw = raw.replace(frag, json.dumps(new, ensure_ascii=False))
        n += 1
    if n:
        if not os.path.exists(p + ".bak-20261112"):
            shutil.copy2(p, p + ".bak-20261112")
        open(p, "w", encoding="utf-8", newline="").write(raw)
    print(rel, "rules changed:", n)
