# 只创建本会话独立的美术工作工程。若正式资产已存在，带回其原 GUID。
$ErrorActionPreference='Stop'
$main='D:\Learning\Unity\逆晓列车'
$studio=Join-Path $env:TEMP 'DawnVfxStudio-01a26f6e'
if(Test-Path -LiteralPath $studio) {
    if((Get-Item -LiteralPath $studio).LinkType -or !(Test-Path "$studio\Assets\Editor") -or !(Test-Path "$studio\ProjectSettings\ProjectVersion.txt")) {throw 'Invalid isolated project'}
    return
}
New-Item -ItemType Directory -Path "$studio\Assets\Editor","$studio\Packages","$studio\ProjectSettings" | Out-Null
Copy-Item "$main\ProjectSettings\ProjectVersion.txt" "$studio\ProjectSettings"
Copy-Item "$main\ProjectSettings\ProjectSettings.asset" "$studio\ProjectSettings"
'{"dependencies":{"com.unity.modules.animation":"1.0.0","com.unity.modules.imageconversion":"1.0.0","com.unity.modules.particlesystem":"1.0.0","com.unity.modules.physics":"1.0.0","com.unity.modules.jsonserialize":"1.0.0"}}' | Set-Content -LiteralPath "$studio\Packages\manifest.json" -Encoding utf8
foreach($dir in 'Assets\Resources\DawnRail\VFX','Assets\DawnRail\Art\VFX') {
    if(Test-Path -LiteralPath "$main\$dir"){
        New-Item -ItemType Directory -Path "$studio\$dir" -Force | Out-Null
        foreach($item in Get-ChildItem -LiteralPath "$main\$dir" -Force){
            if($item.Name -like 'Verification*' -or $item.LinkType){continue}
            Copy-Item -LiteralPath $item.FullName -Destination "$studio\$dir" -Recurse
        }
    }
}
