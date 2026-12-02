param(
    [switch]$Headed,
    [switch]$DryRun
)
# Menjalankan suite smoke. Dijalankan dari mana saja; bekerja relatif ke root repo.
$repo = Split-Path -Parent $PSScriptRoot
Push-Location $repo
try {
    $robotArgs = @("--argumentfile", "automation/config/report.args", "--argumentfile", "automation/config/smoke.args")
    if ($Headed) { $robotArgs += @("-v", "HEADLESS:False") }
    if ($DryRun) { $robotArgs += "--dryrun" }
    $robotArgs += "automation/suites/smoke/smoke.robot"
    robot @robotArgs
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
