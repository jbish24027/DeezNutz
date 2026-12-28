---
name: steamstub-exe-decrypt-for-disasm
description: The Stock Game SkyrimSE.exe .text is SteamStub-encrypted (entropy 8.0), so raw disassembly of a crash address is garbage; decrypt it in memory first with the SteamStub v3 AES-CBC method before analysing any SkyrimSE.exe+OFFSET crash frame.
metadata:
  type: reference
---

`C:\1. AUTHORIA\Stock Game\SkyrimSE.exe` is wrapped by Steam DRM (SteamStub v3.1). Its `.text` reads as pure noise (Shannon entropy ~8.0 bit/byte, AES ciphertext), and the PE entrypoint sits in a `.bind` section, so feeding a `SkyrimSE.exe+XXXXX` crash address straight into capstone gives nonsense - which is why an earlier attempt to disassemble the crash functions "failed" and was wrongly called impossible.

**It IS decryptable offline** (proven 2026-09-06, script `scratchpad/steamstub.py`+`disasm2.py`):
1. Find PE entry RVA; the SteamStub header is the `hsize` bytes just BEFORE the entry file-offset. Working `hsize = 0xF0`.
2. XOR-decrypt the header in place: `key = u32[0]`; for each u32 at x=4,8,...: `plain = enc ^ key; key = enc(original)`. Signature at +4 is ~`0xC0DEC0DE` (accept the off-by-one `0xC0DEC0DF` - still valid; other header sizes give junk signatures).
3. From the header read (`<IIQQIIQIIIIIIIIQQ` at 0): AES key = header[0x58:0x78] (32B), AES-IV-encrypted = header[0x78:0x88] (16B), stolen-bytes = header[0x88:0x98] (16B), plus codeVA(0x1000) and appid(489830).
4. `iv = AES-ECB(key).decrypt(aes_iv)`; `plain = AES-CBC(key,iv).decrypt(stolen_bytes + rawTextSection)`. Write plain over the `.text` file-offset. Decrypted entropy drops to ~6.0; function prologues appear (`48 8b c4 ...`).
5. Map RVAs with the Address Library `versionlib-1-6-1170-0.bin` (`mods/Address Library for SKSE Plugins/...`); attach human names from meh321's `AddressLibraryDatabase/skyrimae.rename` (github raw). Then RIP-relative operands resolve to vtable RTTI names and string literals for readable annotated disassembly.

Two notes proven again 2026-09-08 (re-run clean in ~10 min, script `scratchpad/unstub.py`):
- The IV barely matters. AES-CBC only uses it for the FIRST 16 plaintext bytes, and those are the stolen bytes - so raw `aes_iv` and `AES-ECB(key).decrypt(aes_iv)` both give identical `.text`. Don't burn time on that step.
- Verify the decryption with a free oracle: CrashLoggerSSE prints the faulting instruction, and its bytes must appear at that RVA. `movzx r8d, byte ptr [r14+rbp*1]` = `45 0F B6 04 2E`. A single byte-compare confirms key, IV and the RVA mapping at once.
- Mapping is direct: decrypted[i] is the original `.text` byte at RVA `0x1000+i`. Write it at the section's raw offset and pefile/capstone read the file normally.

Needs `pycryptodome` + `capstone` (both pip-installed here 09-06). Reusable for ANY future `SkyrimSE.exe+OFFSET` crash on this 1.6.1170 Steam build. See [[cpp-toolchain-available]], [[mwm-sleepwait-unpause-render-crash]].
