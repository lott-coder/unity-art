$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
$env:DAWN_VFX_BUILD = "$PSScriptRoot\Build"
$studio = Join-Path $env:TEMP 'DawnVfxStudio-01a26f6e'
& "$PSScriptRoot\studio.ps1"
python -B main.py
if ($LASTEXITCODE) {throw "Authoring failed"}
Copy-Item -LiteralPath "$PSScriptRoot\Forge.cs" -Destination "$studio\Assets\Editor\Forge.cs"
$editor="D:\Unity\UnityApp\2021.3.29f1\Editor\Unity.exe"
$proc = Start-Process -FilePath $editor -WindowStyle Hidden -PassThru -ArgumentList "-batchmode -forgetProjectPath -projectPath ""$studio"" -executeMethod DawnForge.Make -quit -logFile ""$studio\make.log"""
$proc.WaitForExit()
Select-String -Path "$studio\make.log" -Pattern 'error CS|DAWN |Exception|failed|not found|No renderer' -CaseSensitive | Select-Object -Last 25
exit $proc.ExitCode

