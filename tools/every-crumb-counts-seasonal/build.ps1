$ErrorActionPreference = 'Continue'
$src = Split-Path -Parent $MyInvocation.MyCommand.Path
$bld = 'D:\Mods\Code\ecc-seasonal-build'
$vs  = 'C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools'
$env:VCPKG_ROOT = "$vs\VC\vcpkg"
New-Item -ItemType Directory -Force $bld | Out-Null
$log = "$bld\build.log"
"configure $(Get-Date)" | Out-File $log -Encoding utf8
& cmake -S $src -B $bld -G "Visual Studio 17 2022" -A x64 `
  "-DCMAKE_TOOLCHAIN_FILE=$env:VCPKG_ROOT\scripts\buildsystems\vcpkg.cmake" `
  -DVCPKG_TARGET_TRIPLET=x64-windows-static-md -DVCPKG_HOST_TRIPLET=x64-windows `
  "-DCMAKE_MSVC_RUNTIME_LIBRARY=MultiThreaded`$<`$<CONFIG:Debug>:Debug>DLL" `
  "-DFETCHCONTENT_BASE_DIR=D:\Mods\Code\_deps-ecc" *>> $log
"configure exit $LASTEXITCODE" | Out-File $log -Append -Encoding utf8
if ($LASTEXITCODE -eq 0) {
  & cmake --build $bld --config Release --target EveryCrumbCounts *>> $log
  "build exit $LASTEXITCODE" | Out-File $log -Append -Encoding utf8
}
