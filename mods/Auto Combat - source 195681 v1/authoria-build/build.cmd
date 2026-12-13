@echo off
rem Authoria rebuild of AutoCombat.dll. Log: D:\Mods\Code\autocombat-build.log
call :main > "D:\Mods\Code\autocombat-build.log" 2>&1
exit /b %ERRORLEVEL%

:main
setlocal
set "SRC=%~dp0."
set "BUILD=D:\Mods\Code\autocombat-build"
echo [%time%] configure
cmake -S "%SRC%" -B "%BUILD%" -G "Visual Studio 17 2022" -A x64 "-DCMAKE_TOOLCHAIN_FILE=C:/Program Files (x86)/Microsoft Visual Studio/2022/BuildTools/VC/vcpkg/scripts/buildsystems/vcpkg.cmake" -DVCPKG_TARGET_TRIPLET=x64-windows-static-md -DCOMMONLIB_ENABLE_IPO=OFF -DVCPKG_HOST_TRIPLET=x64-windows -DFETCHCONTENT_SOURCE_DIR_COMMONLIBSSE=D:/Mods/Code/_deps-ecc/commonlibsse-src
if errorlevel 1 (
  echo [%time%] CONFIGURE_FAILED
  exit /b 1
)
echo [%time%] build
cmake --build "%BUILD%" --config Release --target AutoCombat -- /m:1 /p:CL_MPCount=8
if errorlevel 1 (
  echo [%time%] BUILD_FAILED
  exit /b 1
)
echo [%time%] BUILD_OK
exit /b 0
