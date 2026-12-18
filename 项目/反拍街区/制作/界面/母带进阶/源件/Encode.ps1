param([string]$RenderRoot,[string]$Delivery,[string]$Ffmpeg)
$ErrorActionPreference='Stop'
$vid=Join-Path $Delivery '预览/母带进阶-界面动效排演.mp4'
$frames=Join-Path $RenderRoot 'reel/%04d.jpg'
& $Ffmpeg -y -loglevel error -framerate 60 -i $frames -an -c:v libx264 -threads 5 -preset fast -crf 15 -pix_fmt yuv420p -colorspace bt709 -movflags +faststart $vid
if($LASTEXITCODE){throw 'video'}
& $Ffmpeg -loglevel error -xerror -i $vid -f null -
if($LASTEXITCODE){throw 'decode'}
& $Ffmpeg -hide_banner -i $vid -map 0:v:0 -c copy -f null - 2>&1|ForEach-Object { $_.ToString() }|Select-String "Duration|Video:|frame="
