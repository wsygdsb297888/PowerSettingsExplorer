# Build Power Settings Explorer (zh-CN) without Visual Studio / MSVC.
# Requires Rust GNU toolchain:
#   rustup toolchain install stable-x86_64-pc-windows-gnu --profile minimal
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

$cargo = Get-Command cargo -ErrorAction SilentlyContinue
if (-not $cargo) {
    $local = Join-Path $env:USERPROFILE '.cargo\bin\cargo.exe'
    if (Test-Path -LiteralPath $local) { $cargo = Get-Item -LiteralPath $local }
}
if (-not $cargo) { throw 'Rust/cargo not found. Install: https://www.rust-lang.org/tools/install' }
$rustc = Join-Path (Split-Path -Parent $cargo.Source) 'rustc.exe'
$toolchain = 'stable-x86_64-pc-windows-gnu'

# Rustup's bundled MinGW ld cannot handle non-ASCII (Chinese) output paths; use an ASCII target dir.
$targetDir = if ($env:PSE_GNU_TARGET_DIR) { $env:PSE_GNU_TARGET_DIR } else { Join-Path $env:TEMP 'pse_target' }
$libDir = if ($env:PSE_GNU_LIB_DIR) { $env:PSE_GNU_LIB_DIR } else { Join-Path $env:TEMP 'pse_mingw_libs' }
New-Item -ItemType Directory -Force -Path $targetDir, $libDir | Out-Null

# rust-mingw omits three Windows import libraries; build minimal ones with lld-link.
$sysroot = & $rustc "+$toolchain" --print sysroot
if ($LASTEXITCODE -ne 0) { throw "Rust GNU toolchain not installed. Run: rustup toolchain install $toolchain --profile minimal" }
$lld = Join-Path $sysroot 'lib\rustlib\x86_64-pc-windows-gnu\bin\gcc-ld\lld-link.exe'
if (-not (Test-Path -LiteralPath $lld)) { throw "lld-link.exe not found: $lld" }

$defs = @{
    powrprof = @('PowerWriteSettingAttributes', 'PowerGetActiveScheme', 'PowerReadFriendlyName')
    shlwapi  = @('SHLoadIndirectString')
    uxtheme  = @('SetWindowTheme')
}
foreach ($name in $defs.Keys) {
    $defPath = Join-Path $libDir "$name.def"
    $lines = @("LIBRARY $name.dll", 'EXPORTS') + $defs[$name]
    Set-Content -LiteralPath $defPath -Value $lines -Encoding Ascii
    $libPath = Join-Path $libDir "$name.lib"
    & $lld /lib "/def:$defPath" "/out:$libPath" /machine:x64 | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "lld-link failed for $name" }
    Copy-Item -LiteralPath $libPath -Destination (Join-Path $libDir "lib$name.a") -Force
}

if (Get-Command python -ErrorAction SilentlyContinue) {
    & python (Join-Path $root 'scripts\generate_catalog.py')
    if ($LASTEXITCODE -ne 0) { throw 'Catalog generation failed' }
}

$env:CARGO_TARGET_DIR = $targetDir
$env:RUSTFLAGS = "-L native=$libDir"
& $cargo.Source "+$toolchain" build --release
if ($LASTEXITCODE -ne 0) { throw 'cargo build failed' }

$exe = Join-Path $targetDir 'release\power-settings-explorer.exe'
if (-not (Test-Path -LiteralPath $exe)) { throw "Build output missing: $exe" }
$dist = Join-Path $root 'dist'
New-Item -ItemType Directory -Force -Path $dist | Out-Null
$out = Join-Path $dist 'power-settings-explorer-zh-CN.exe'
Copy-Item -LiteralPath $exe -Destination $out -Force

Write-Host ''
Write-Host "Built: $out"
Write-Host "Size:  $((Get-Item -LiteralPath $out).Length) bytes"