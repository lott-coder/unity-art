离线模型统一 from kit import * ，所有函数在各文件 def build(): 内调用，我会自动为你们分别建根。
group('PartName') 选择相对分组，后续形体均属于该网格，可多次进入同组，材质自动再分。名称ASCII（如 TeamFlag），尽量按可替换、可独立挑选的实际部件分，勿过细。
box(center,size,c,rot=(0,0,0),k='solid') 单位米，欧拉角度依次绕 X,Y,Z，正Y旋转90度将Z转向X。center,size都是三元组。所有函数c颜色为6位十六进制字符串(可带#)。
beam(a,b,w,h,c,k='solid') 沿两点方梁，w水平宽度，h高，竖直梁宽X厚Z
rod(a,b,r,c,n=10,k='solid',r2=None) 两点带封口圆柱或变径  默认10边
quad(a,b,c,d,color,k='solid') 和 tri(a,b,c,color,k='solid') 顶点为三元组，法线按 numpy.cross(b-a,c-a)；所有材质按双面渲染，但仍建议法线朝外。
label(text,center,width,height,c,bg,face='S',k='solid') 仅横平竖直平面，S 朝-Z，N朝+Z，W朝-X，E朝+X，U朝+Y从南向北读。文字自动缩放占底板85%，纯色背景矩形，传英文数字，支持少量中文。用共享贴图集。请节制，80块以内且重复内容可复用。
entry(center,face) 统一可进入门牌，附于入口右侧门柱。中心为牌面中点坐标，宽0.66米高1.10米，青绿竖牌、暖黄门扇和白框；请确保牌背靠墙。
k='solid' 基础双色投影，'glass' 全透薄玻璃（淡青低反，颜色取明亮青蓝，单面片勿堆），'metal' 金属，'lit' 店铺灯窗或檐下软灯带，'edge' 微光防滑条/安全标记，'dry' 室内与有顶地面（避雨，不反光），'wet' 露天铺面（雨天反光），'beacon' 终拍亮，'relay' 沿途亮灯，'mirror' 镜面（渐变反光），'shade' 室内陈设略亮。材质可用关键字参数 k= 。导出以色/UV区分种类，玻璃单独材质。
全局颜色常量 BONE='fff3dc'，WHITE='f7fcff'，INK='182b49'，NAVY='254476'，BLUE='2364cf'，CYAN='32c9da'，ORANGE='ff632e'，GOLD='ffbf32'，TEAL='148a98'，STEEL='6686a0'。自配色直接传十六进制。禁用跨项目资产或商标。独立几何图案和标准工业涂装。日间充分亮，阴影冷。超过65k顶点自动拆。各单件建议控制在2~6万三角面，优先质量。