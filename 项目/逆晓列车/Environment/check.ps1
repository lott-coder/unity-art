$ErrorActionPreference = 'Stop'
$proj='D:\Learning\Unity\逆晓列车'
$env:NX_SCREEN=Join-Path $PSScriptRoot 'Review'
$checkDir=Join-Path $proj 'Assets\DawnRail\Art\Environment\StationArtChecks'
New-Item -ItemType Directory -Path $checkDir -ErrorAction Stop | Out-Null
try {
    foreach($ext in '.cs','.asmdef'){
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot ('StationArtChecks'+$ext)) -Destination $checkDir
    }
    Set-Location $proj
    & .\.unity-tools\UnityTools.ps1 unity-test --project . --editor 'D:\Unity\UnityApp\2021.3.29f1\Editor\Unity.exe' --platform PlayMode --assembly DawnRail.Art.Environment.Checks --output $env:NX_SCREEN
    $rc=$LASTEXITCODE
} finally {
    foreach($suffix in '.cs','.asmdef','.cs.meta','.asmdef.meta'){
        $file=Join-Path $checkDir ('StationArtChecks'+$suffix)
        if(Test-Path -LiteralPath $file){Remove-Item -LiteralPath $file}
    }
    if(!(Get-ChildItem -Force -LiteralPath $checkDir)){
        Remove-Item -LiteralPath $checkDir
        if(Test-Path -LiteralPath "$checkDir.meta"){Remove-Item -LiteralPath "$checkDir.meta"}
    }
}
exit $rc
