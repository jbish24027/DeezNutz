@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul 2>&1
dumpbin /nologo /exports AuthoriaReShadeBeforeUI.dll
dumpbin /nologo /disasm:nobytes AuthoriaReShadeBeforeUI.dll > disasm.txt
dumpbin /nologo /dependents AuthoriaReShadeBeforeUI.dll
