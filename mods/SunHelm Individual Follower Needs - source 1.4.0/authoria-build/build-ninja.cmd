@echo off
rem Authoria rebuild of SunHelmFollowerNeeds.dll with Ninja: one compiler process per file, so a random
rem cl.exe crash (unstable CPU) only loses that one file and a rerun continues from there.
rem Log: D:\Mods\Code\shfn-ninja.log   Usage: build-ninja.cmd [max tries, default 40]
setlocal
set "SRC=%~dp0."
set "BUILD=D:\Mods\Code\shfn-ninja"
set "LOG=D:\Mods\Code\shfn-ninja.log"
set "VS=C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools"
set "MAX=%1"
if "%MAX%"=="" set "MAX=40"
call "%VS%\VC\Auxiliary\Build\vcvars64.bat" > nul
echo [%time%] configure > "%LOG%"
if not exist "%BUILD%\build.ninja" (
  cmake -S "%SRC%" -B "%BUILD%" -G Ninja -DCMAKE_BUILD_TYPE=Release "-DCMAKE_TOOLCHAIN_FILE=%VS%/VC/vcpkg/scripts/buildsystems/vcpkg.cmake" -DVCPKG_TARGET_TRIPLET=x64-windows-static-md -DVCPKG_HOST_TRIPLET=x64-windows -DCOMMONLIB_ENABLE_IPO=OFF -DFETCHCONTENT_SOURCE_DIR_COMMONLIBSSE=D:/Mods/Code/_deps-ecc/commonlibsse-src >> "%LOG%" 2>&1
  if errorlevel 1 (
    echo [%time%] CONFIGURE_FAILED >> "%LOG%"
    exit /b 2
  )
)
set /a N=0
:loop
set /a N+=1
echo [%time%] try %N% >> "%LOG%"
cmake --build "%BUILD%" --target SunHelmFollowerNeeds -- -k 0 -j 4 > "%BUILD%\last-try.log" 2>&1
if not errorlevel 1 (
  echo [%time%] BUILD_OK after %N% tries >> "%LOG%"
  exit /b 0
)
findstr /R /C:"error C[02-9]" /C:"error C1[1-9]" /C:"error LNK" "%BUILD%\last-try.log" >> "%LOG%"
if not errorlevel 1 (
  echo [%time%] REAL_ERROR >> "%LOG%"
  exit /b 3
)
if %N% GEQ %MAX% (
  echo [%time%] GAVE_UP after %N% tries >> "%LOG%"
  exit /b 1
)
goto loop

