@echo off
call "C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\VC\Auxiliary\Build\vcvars64.bat" >nul
set PATH=C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\Common7\IDE\CommonExtensions\Microsoft\CMake\Ninja;%PATH%
cd /d C:\stb\src
cmake -S ports/flat-universal/SkyTimber -B C:\stb\n -G Ninja -DCMAKE_BUILD_TYPE=Release -DSKYTIMBER_DEVTOOLS=OFF -DCOMMONLIB_ENABLE_IPO=OFF -DBUILD_TOOLS=OFF -DBUILD_XAUDIO_WIN8=OFF -DBUILD_XAUDIO_WIN10=OFF -DBUILD_XAUDIO_REDIST=OFF -DBUILD_XINPUT=OFF -DSKSE_SUPPORT_PATCH_SAFETY=ON -DFETCHCONTENT_SOURCE_DIR_HDE64=C:/stb/src/external/minhook -DSKYTIMBER_MULTI_RUNTIME=ON > C:\stb\nconf.log 2>&1
echo configure %errorlevel%
cmake --build C:\stb\n --target SkyTimber -j 8 > C:\stb\nbuild.log 2>&1
echo build %errorlevel%
if errorlevel 1 cmake --build C:\stb\n --target SkyTimber -j 2 -k 0 > C:\stb\nbuild2.log 2>&1
echo build2 %errorlevel%
dir /s /b C:\stb\n\SkyTimber.dll
