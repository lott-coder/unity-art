"""Self-contained offline mixer. Previews are compressed separately and never published to Unity."""
from reel import *
from desk import encode
import json
from city import tunes,loopkeys
from idents import places,records
from deploy import new
rotations={
    '试听剪辑':[(k,k) for k in ['全城开麦','拳脚与击木','正拍与双终场','十路危险','十二张盘','拖钩预告前后']],
    '弥音':[(k,actions[k]['name']) for k in actions if k.startswith('Bat') and 'BatO' not in k]+[('BatPerfect','正拍全垒打'),('MioTurn','返场换侧'),('BatWind','短风'),('BatWide','挥棒'),('BatDown','下劈')],
    '正拍与蓄力':list(zip('BeatPrep BeatOpen BeatClose BeatSweet ChargeStart ChargeFull ChargeLate ChargeRelease DriveCharge DriveRush FlyBody FlyWall'.split(),'起拍 开窗 收窗 踩准 起蓄 满蓄 过窗 松手 过载 破浪 撞人 弹墙'.split(),strict=True)),
    '双人终场':[('SuperReady','满槽'),('BeatSuper','阿拍起手'),('MioSuper','弥音起手')]+[(k,actions[k]['name']) for k in actions if k.startswith(('BatO','DriveO'))],
    '危险':[(p+k,label+suffix) for k,label in zip(calls,'拖钩 切光 长钩 近震 横波 定切 低环 静音柱 冲刺 回冲'.split(),strict=True) for p,suffix in [('Warn','预告'),('Fire','出手')]]+[('HookReel','收钩'),('HookPull','拉回'),('ZeroGap','假停')],
    '首领':[(k+p,label+suffix) for k,label in zip(['Anchor','Twin','Zero'],['锚王','双频','静默']) for p,suffix in [('Intro','到场'),('Break','破势'),('Phase','半血'),('Down','落败')]],
    '唱片':[('Proc'+k,row['name']) for k,row in zip(records,table('disc'),strict=True)],
    '地图与界面':list(zip(['ChooseBeat','ChooseMio','MapScan','MapLock','RareInstall',*places,'MapFM','DropExit','CityLive'],
      '阿拍 弥音 扫路线 分支落定 稀有装片 霓潮码头 霓虹高架 冷库球场 船坞擂台 镜幕影棚 天线剧场 汇流广场 天穹总台 选角地图 电台过门 全城复播'.split(),strict=True))}
info={k:[label,tunes[k][0],tunes[k][1]] for k,label in zip(groups,'霓潮码头 霓虹高架 锚王 双频 汇流广场 静默'.split())}
def console():
    bank={}
    assert new==set(y for x in rotations.values() for y,_ in x if y in new)|set(loopkeys)
    for p in [*sorted(OUT.glob('*.wav')),*[AUD/(key+'.wav') for key,_ in rotations['试听剪辑']],WAV/'Needle.wav' if (WAV/'Needle.wav').is_file() else HOME.parent/'二版/母版/Needle.wav']:
        bank[p.stem]=encode(p)
    s=Path(__file__).with_name('city.html').read_text('utf8')
    for tag,a in [('BANK',bank),('LABELS',rotations),('MOVES',combos()),('SETS',info)]:
        s=s.replace('___'+tag+'___',json.dumps(a,ensure_ascii=False,separators=(',',':')))
    desk=HOME/'全城开麦试听台.html'
    desk.write_text(s,encoding='utf-8')
    print(len(bank),desk.stat().st_size)
if __name__=='__main__':console()

