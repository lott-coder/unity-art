$ErrorActionPreference='Stop'
$here = $PSScriptRoot
$project = 'D:\Learning\Unity\逆晓列车'
$folder = Join-Path $project 'Assets\DawnRail\Art\Player\PlaybackTest_01a26f6d'
if (Test-Path -LiteralPath $folder) {throw 'Test folder already exists'}
[void](New-Item -ItemType Directory -Path $folder)
try {
  [IO.File]::WriteAllText((Join-Path $folder "DawnRail.Art.MxPlayback.asmdef"), '{"name":"DawnRail.Art.MxPlayback","optionalUnityReferences":["TestAssemblies"],"autoReferenced":false}')
  Copy-Item -LiteralPath (Join-Path $here 'MxPlayback.cs') -Destination $folder
  Set-Location $project
  & .\.unity-tools\UnityTools.ps1 unity-test --project . --editor 'D:\Unity\UnityApp\2021.3.29f1\Editor\Unity.exe' --platform PlayMode --assembly DawnRail.Art.MxPlayback --output (Join-Path $here 'Validation')
  $rc=$LASTEXITCODE
} finally {
  foreach ($file in 'MxPlayback.cs','MxPlayback.cs.meta','DawnRail.Art.MxPlayback.asmdef','DawnRail.Art.MxPlayback.asmdef.meta'){
    $path=Join-Path $folder $file
    if (Test-Path -LiteralPath $path) {Remove-Item -LiteralPath $path -Force}
  }
  if (!(Get-ChildItem -LiteralPath $folder -Force)) {
    Remove-Item -LiteralPath $folder
    if(Test-Path -LiteralPath ($folder+'.meta')) {Remove-Item -LiteralPath ($folder+'.meta') -Force}
  }
}
exit $rc
