$media=foreach($a in 'https://fabiensanglard.net/sf2_sound_system/s22.oki.raw.mp3','https://fabiensanglard.net/sf2_sound_system/select.mp3'){
    $f=Invoke-WebRequest -Uri $a -TimeoutSec 9
    [Convert]::ToBase64String($f.Content)
}
$media | uv run --with-requirements ../源件/requirements.txt python 源件/compare.py
