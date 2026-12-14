$ErrorActionPreference='Stop'
$proj='D:/やりたい放題/驮春记'
$env:MM_PLAY=(Resolve-Path -LiteralPath "$PSScriptRoot/../预览").Path
$checks="$proj/Assets/SpringTown/Proof79f3"
if(Test-Path -LiteralPath $checks){throw "A test already exists"}
New-Item -ItemType Directory -Path $checks|Out-Null
try{
 Copy-Item -LiteralPath "$PSScriptRoot/SaddleTest.cs","$PSScriptRoot/SaddleTest.asmdef" -Destination $checks
 Set-Location $proj
 & .\.unity-tools\UnityTools.ps1 unity-test --project . --editor 'D:\Unity\Unity 2021.3.53f1\Editor\Unity.exe' --platform PlayMode --assembly SpringTown.Proof --output $env:MM_PLAY
 $result=$LASTEXITCODE
}finally{
 foreach($file in @('SaddleTest.cs','SaddleTest.asmdef','SaddleTest.cs.meta','SaddleTest.asmdef.meta')){if(Test-Path -LiteralPath "$checks/$file"){Remove-Item -LiteralPath "$checks/$file"}}
 if(!(Get-ChildItem -LiteralPath $checks -Force)){Remove-Item -LiteralPath $checks; if(Test-Path -LiteralPath "$checks.meta"){Remove-Item -LiteralPath "$checks.meta"}}
}
exit $result
