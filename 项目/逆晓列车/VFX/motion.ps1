$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
$env:DAWN_VFX_BUILD = "$PSScriptRoot\Build"
$studio = Join-Path $env:TEMP 'DawnVfxStudio-01a26f6e'
'Forge.cs','Motion.cs' | ForEach-Object { Copy-Item -LiteralPath (Join-Path $PSScriptRoot $_) -Destination "$studio\Assets\Editor" }
$editor="D:\Unity\UnityApp\2021.3.29f1\Editor\Unity.exe"
$proc = Start-Process -FilePath $editor -WindowStyle Hidden -PassThru -ArgumentList "-batchmode -forgetProjectPath -projectPath ""$studio"" -executeMethod DawnForge.Reel -quit -logFile ""$studio\motion.log"""
$proc.WaitForExit()
Select-String -Path "$studio\motion.log" -Pattern 'error CS|DAWN |Exception' -CaseSensitive | Select-Object -Last 25
if(!$proc.ExitCode) { python plates.py motion }
