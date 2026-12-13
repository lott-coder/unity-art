from plates import *
base=Path('Build/Check')
rows=[('Melee-Normal','弹反接触'),('Melee-Reduced','减闪 · 保留截弧'),('Melee-Arc','流弧 · 腰侧双弧'),('Melee-Sun','坠日 · 厚弧'),('Melee-Range','追光 · 双线与目标'),('Melee-WindLanes','风道 · 线间安全区'),('Melee-RailSeal','封轨 · 中央安全区'),('Station','站钟与纪念票')]
board,d=header(1640,2141,'近身与关卡','Unity PlayMode    /    1920 × 1080    /    57°',amber,'06')
for i,(key,title) in enumerate(rows):
    x=32+i%2*796;y=104+i//2*505
    im=Image.open(base/(key+'.png'))
    assert im.size==(1920,1080)
    board.paste(im.resize((780,439),Image.Resampling.LANCZOS),(x,y))
    label(d,x+4,y+466,f'{i+1:02d}',16,amber,True)
    label(d,x+46,y+466,title,21,ivory,True)
board.save('Review/06.jpg',quality=96,subsampling=0)
board.thumbnail((1200,1572))
board.save('Build/small.jpg',quality=95)

