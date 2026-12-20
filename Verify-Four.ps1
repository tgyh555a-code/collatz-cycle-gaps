param([Parameter(Mandatory=$true)][string]$Mathlib)
$ErrorActionPreference = 'Stop'
$previousLeanPath = $env:LEAN_PATH
Push-Location -LiteralPath $PSScriptRoot
try {
    python -B .\verify_four.py
    if ($LASTEXITCODE -ne 0) { throw 'Python certificate failed.' }
    $root = (Resolve-Path -LiteralPath $Mathlib).Path
    $deps = @("$root\.lake\build\lib\lean") + @(
        Get-ChildItem -LiteralPath "$root\.lake\packages" -Directory |
          ForEach-Object { $_.FullName + "\.lake\build\lib\lean" }
    )
    $env:LEAN_PATH = $deps -join ';'
    foreach ($file in @('FourChecks.lean')) {
        $log = @(lean +leanprover/lean4:v4.19.0 $file)
        if ($LASTEXITCODE -ne 0 -or ($log -match 'sorryAx')) {
            $log
            throw "$file failed."
        }
        $log
    }
    Write-Output 'Exact checks, FourChecks.lean passed.'
} finally {
    $env:LEAN_PATH = $previousLeanPath
    Pop-Location
}















