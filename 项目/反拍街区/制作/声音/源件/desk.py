"""Build a self-contained offline listening console. Compression is preview-only."""
from studio import *
import base64,io,json
groups={
'拳脚':('Swing SwingKick SwingHeavy SwingAir Jab Jab2 Elbow Elbow2 Sweep Sweep2 Duck Shoulder KickBreak Lift Launch Windmill AirLeft AirRight Slam AirSlam Bounce',
        '短拳挥空 低扫挥空 重击挥空 空踢挥空 刺拳 刺拳Ⅱ 回肘 回肘Ⅱ 低扫 低扫Ⅱ 下潜 肩撞 侧踹 上踢挑飞 仅挑空升音 风车 左脚 右脚 下砸 跟砸 弹地'),
'攻防':('Block Armored Break DropBreak Interrupt Swap Shadow Pincer TakeHit KO Step1 Step2 Jump Land Slide AirSlide Dodge',
        '护住 硬扛 真破防 总控破势 打断 反拍换位 影子接脚 两面夹打 本体受创 击倒 左步 右步 起跳 落地 滑步 空中掠步 精准滑避'),
'危险':('WarnRush FireRush WarnHammer FireHammer WarnWave FireWave WarnTrack FireTrack WarnQuake FireQuake Double WarnSecond FireSecond Frenzy',
        '冲撞预告 冲撞 重砸预告 重砸 音波预告 音波 整轨预告 整轨冲击 拍地预告 拍地 假停顿 第二拍预告 第二击 半血变拍'),
'评级与界面':('Switch Confirm Back Denied Transition Record Pause Resume Retry RankC RankB RankA RankS RankSS RankSSS',
        '切换 确认落针 返回 不可选 过场 获得唱片 暂停 继续 重开 评级C 评级B 评级A 评级S 评级SS 评级SSS'),
'电台与街区':('Title Select Corner Alley Platform Roof Booth WaveStart Clear DropIntro Win Lose',
        '标题找台 选唱片 街口 后巷 站台 天台 直播间 新一波 场间清场 总控入场 电台回归 断播')}
reel=[('夺台之夜','从找台到夺回电台','00:07 选片　00:12 街战　00:32 降温　00:37 总控　00:56 夺台'),
      ('短打与夹击','追打与反拍','00:00 挑空接砸　00:05 硬扛与破防　00:08 换位夹打'),
      ('巡查队与双拍','危险预告','每两秒换招。第 10 秒起整轨冲击、假停顿、第二次预告与释放'),
      ('双拍截断对照','双拍混音 · 修前 / 修后','前后各 5.1 秒，同一攻击时点与音量，只调整被替换的尾音'),
      ('拍地预告对照','拍地泛音 · 修前 / 修后','前后各 1.32 秒，比较破势碎响下的低声部和金属泛音'),
      ('街战截断对照','街战混音 · 修前 / 修后','前后各 5.1 秒，重砸结束时收短余音'),
      ('调台和评级','调台和评级','切换、落针、拿片、六次升阶与断播重来'),
      ('五处进场','五处进场','街口、后巷、站台、天台、直播间'),
      ('八处循环','八处接缝','每 3 秒一条，中间为接缝。标题、街战三层、选片、总控三层')]
def encode(p):
    import subprocess, imageio_ffmpeg
    output=subprocess.check_output([imageio_ffmpeg.get_ffmpeg_exe(),'-loglevel','error','-i',str(p),'-c:a','libvorbis','-q:a','5','-f','ogg','pipe:1'])
    return base64.b64encode(output).decode()
def build():
    tracks={f.stem:encode(f) for f in sorted(WAV.glob('*.wav'))}
    groups2={g:list(zip(kk.split(),labels.split(),strict=True)) for g,(kk,labels) in groups.items()}
    assert set(tracks)==set('Street Heat Hype Drop DropHeat DropDouble'.split())|{s[0] for v in groups2.values() for s in v}
    for k,_,_ in reel:tracks[k]=encode(PLAY/(k+'.wav'))
    path=ROOT/'反拍电台.html'
    s=Path(__file__).with_name('console.html').read_text('utf8')
    s=s.replace('__BANK__',json.dumps(tracks,ensure_ascii=False,separators=(',',':'))).replace('__GROUPS__',json.dumps(groups2,ensure_ascii=False)).replace('__REEL__',json.dumps(reel,ensure_ascii=False))
    path.write_text(s,encoding='utf8')
    print(path,path.stat().st_size)
if __name__=='__main__':build()
