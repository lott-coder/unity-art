$ErrorActionPreference='Stop'
$source=$PSScriptRoot
$env:DAWN_VFX_REPORT=Join-Path $source 'Build\Check'
$project='D:\Learning\Unity\逆晓列车'
Set-Location -LiteralPath $project
$local='Assets\DawnRail\Art\VFX\Verification01a26f6e'
New-Item -ItemType Directory -Path $env:DAWN_VFX_REPORT,$local -Force | Out-Null
'{"name":"DawnRail.VFX.ArtCheck","optionalUnityReferences":["TestAssemblies"],"autoReferenced":false}' | Set-Content -LiteralPath "$local\DawnRail.VFX.ArtCheck.asmdef" -Encoding utf8
Copy-Item "$source\ArtCheck.cs" "$local\ArtCheck.cs"
try {
    & .\.unity-tools\UnityTools.ps1 unity-test --project . --editor "D:\Unity\UnityApp\2021.3.29f1\Editor\Unity.exe" --platform PlayMode --assembly DawnRail.VFX.ArtCheck --output "$source\Build\Check" --timeout 420
    $result=$LASTEXITCODE
} finally {
    foreach($k in 'ArtCheck.cs','ArtCheck.cs.meta','DawnRail.VFX.ArtCheck.asmdef','DawnRail.VFX.ArtCheck.asmdef.meta'){
        $file=Join-Path $local $k
        if(Test-Path -LiteralPath $file) {Remove-Item -LiteralPath $file}
    }
    if(!(Get-ChildItem -LiteralPath $local -Force)) {
        Remove-Item -LiteralPath $local
        if(Test-Path -LiteralPath "$local.meta"){Remove-Item -LiteralPath "$local.meta"}
    }
}
exit $result
