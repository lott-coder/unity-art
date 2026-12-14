using UnityEngine;
using static UnityEngine.Mathf;
public static partial class Loom{
 static void Hush(string id,Vector3 at,float size,string color,float ta,float tb,float tc,float peak=.76f){
  var g=Set(id,"Soft",color,at,U*size,X*32);
  Fade(g,ta,0,tb,peak,tc,0);Scale(g,ta,.42f,tb,1,tc,1.19f);
 }
 static void Wind(string id,string geo,string color,Vector3 at,float a,float b,float ta,float tb,float strength=.8f,Vector3 tilt=default){
  var g=Set(id,geo,color,at,U,tilt);Scale(g,ta,a,ta+(tb-ta)*.44f,Lerp(a,b,.77f),tb,b);
  Fade(g,ta,0,ta+(tb-ta)*.12f,strength,ta+(tb-ta)*.42f,strength*.66f,tb,0);
 }
 static void Flit(string id,string face,string dye,Vector3 p,Vector3 target,float arc,float size,float start,float end,bool reverse=false){
  var g=Set(id,face,dye,p,U*size);var mid=Vector3.Lerp(p,target,reverse?.37f:.67f)+Y*arc;
  var first=V(Rand(12,54),Rand(-33,31),Rand(-52,64));float twist=Rand(-146,154);
  float d=end-start;Vector3 extra=Rand(-.25f,.25f)*Z*arc;
  Move(g,(start,p),(start+.23f*d,Vector3.Lerp(p,mid,.59f)+extra),(start+.48f*d,mid),(start+.78f*d,Vector3.Lerp(mid,target,.6f)+Y*.17f*arc),(end,target));
  Spin(g,(start,first),(start+d*.42f,first+V(78,26,twist*.62f)),(end,first+V(134,68,twist)));
  Scale(g,start,.05f,start+d*.19f,1,start+d*.61f,.92f,end,.19f);
  Fade(g,start,0,start+d*.09f,1,start+d*.65f,.94f,end,0);
 }
 static void Sprinkle(int n,Vector3 ctr,string face,string mat,float radius,float height,float size,float start,float end,bool inward=false){
  for(int i=0;i<n;i++){
   float a=i*2.4f+Rand(-.28f,.28f);Vector3 from=ctr+Rad(a)*Rand(.019f,.18f),to=ctr+Rad(a)*Rand(.54f,1f)*radius+Y*height*Rand(.15f,.84f);
   Flit(face+i,face,mat,inward?to:from,inward?from:to,Rand(.19f,.68f)*height,size*Rand(.65f,1.24f),start+Rand(0,.18f)*(end-start),end-Rand(0,.138f)*(end-start),inward);
  }
 }
 static void Brush(int i){
  Start("Brush"+i,i==3?.52f:.34f);
  var pivot=Node("Palm");float dir=i==2?-1:1;
  Vector3 Pose(float y)=>V(-7,dir*y,i==1?11:-9);
  Spin(pivot,(0,Pose(-79)),(.15f,Pose(-49)),(.31f,Pose(-4)),(.56f,Pose(48)),(.82f,Pose(78)),(1,Pose(92)));
  Move(pivot,(0,Y*.61f),(.31f,Y*.81f),(.6f,Y*.94f),(1,Y*1.11f));
  for(int j=0;j<3;j++){
   var g=Set("Wash"+j,"Silk"+i,j==0?"Shadow":j==1?"Jade":"Amber",Y*(.058f*j),U*(1-.048f*j),V(j*2,-dir*(17*j),j*6),pivot);
   float offset=j*.05f;Scale(g,0,.17f,.13f+offset,.68f,.31f,1,.54f,1.04f,.8f,1.08f,1,1.12f);
   Fade(g,offset,0,.21f+offset,.72f,.4f+offset,j==1?.97f:.77f,.83f+offset,0,1,0);
  }
  for(int k=0;k<=i;k++){
   var st=Set("Thread"+k,"Crescent",k==i?"Amber":"Jade",Y*(.09f+k*.054f),U*(1.39f+i*.21f-k*.145f),V(4*k,-dir*(12+7*k),0),pivot);
   Scale(st,0,.21f,.18f,.73f,.31f,1,.54f,1.03f,.82f,1.11f);
   Fade(st,0,0,.16f,.74f,.48f,.97f,.77f+.04f*k,0,1,0);
  }
  for(int j=0;j<i;j++){
   float z=1.39f+i*.164f-j*.19f;
   var g=Branch("Flowering"+j,V(-dir*(.23f+j*.36f),j*.065f,z),.98f-j*.095f,V(-19,dir*(17+j*23)+(dir<0?180:0),9+j*6),pivot);
   Scale(g,0,0,.12f+j*.05f,.29f,.31f,1,.49f,.98f,.76f+j*.055f,0,1,0);
  }
  for(int j=0;j<4+i*4;j++){
   float k=(float)j/(4+i*4);var d=Rad(dir*(k*2.31f-1.14f));
   var p=d*(1.11f+i*.17f)+Y*(.81f+.2f*k);
   Flit("Scatter"+j,j%4==0?"Bloom":j%2==0?"Petal":"Blade","Plum",p,p+d*Rand(.24f,.76f)+Y*Rand(-.26f,.37f)+X*dir*.37f,Rand(.12f,.38f),Rand(.17f,.31f),.04f+k*.45f,.73f+k*.27f);
  }
  End();
 }
 static void Shell(){
  Start("Contact",.18f);
  var s=Set("Heart","Dust","Thread",O,V(.57f,.94f,1),V(29,0,-32));Scale(s,0,.58f,.11f,1,.36f,.52f,1,0);
  Sprinkle(5,O,"Dust","Amber",.39f,.23f,.134f,0,1);End();
  Start("Peel",.3f);
  var g=Set("Fissure","Crack","Plum",O,U*1.76f,X*27);
  Scale(g,0,.51f,.14f,1,.76f,1.08f,1,1.1f);Fade(g,0,1,.55f,1,1,0);
  Flit("Spark","Slash","Ice",O,X*.23f+Y*.18f,.02f,.54f,0,.53f);
  Sprinkle(5,O,"Shard","Ice",.56f,.39f,.27f,.06f,1);End();
  Start("Break",.72f);Hush("Flash",O,3.29f,"Ice",0,.044f,.27f,.91f);
  for(int i=0;i<2;i++){
   Wind("Burst"+i,"Ring",i==0?"Ice":"Amber",O,.29f,1.73f+i*.37f,.034f+i*.047f,.44f+i*.13f,.88f,V(i*63,0,0));
   var fissure=Set("Split"+i,"Crack","Plum",O,U*(2.63f+i*.36f),V(16+i*62,0,i*27));
   Fade(fissure,0,1,.09f,1,.37f,0);Scale(fissure,0,.26f,.07f,.85f,.37f,1);
  }
  for(int j=0;j<18;j++){
   float t=j*2.4f;var dir=Rad(t);var from=dir*.22f;
   Flit("Slate"+j,"Shard","Plum",from,dir*Rand(.89f,2.12f)-Y*Rand(.15f,.69f),Rand(.24f,1.31f),Rand(.26f,.71f),Rand(0,.088f),Rand(.57f,.97f));
  }
  Sprinkle(11,O,"Petal","Plum",1.21f,1.45f,.29f,.11f,1);End();
  Start("Recoat",.56f);
  for(int i=0;i<3;i++)Wind("Bind"+i,"Crescent","Ice",Y*(.52f*i-.48f),1.44f,.34f,i*.09f,.92f,.79f,V(17,129*i,0));
  Sprinkle(14,O,"Shard","Ice",1.73f,1.03f,.74f,0,.93f,true);Hush("Glaze",O,2.74f,"Ice",.55f,.86f,1,.49f);End();
  Start("Purify",1.85f);
  Sprinkle(15,Y*.67f,"Shard","Ice",1.94f,1.32f,.38f,0,.52f);
  for(int j=0;j<3;j++){
   var q=Branch("Thaw"+j,Y*.28f,1.82f,Y*(j*120+44)+Z*24);
   Scale(q,0,0,j*.084f+.129f,0,.39f+j*.055f,1,.67f,.98f,.88f,0);
   Wind("Spring"+j,"Hem","Thread",Y*(.08f+.19f*j),.24f,1.84f+j*.33f,j*.054f+.12f,.67f+j*.065f);
  }
  Sprinkle(22,Y*.52f,"Bloom","Plum",2.31f,3.61f,.43f,.17f,1);Hush("Thaw",Y*1.24f,4.18f,"Glow",.12f,.32f,.7f);End();
 }
 static void Combat(){
  for(int i=1;i<=3;i++)Brush(i);
  Shell();
  Start("Plant",.48f);Wind("Ripples","Hem","Amber",Y*.09f,.18f,2.98f,0,1);
  Sprinkle(13,Y*.18f,"Blade","Plum",1.57f,.65f,.34f,.04f,.94f);Hush("Bed",Y*.32f,1.9f,"Amber",.03f,.28f,.92f);End();
  Start("Recall",.28f);
  var f=Set("FlyingSeed","Kernel","Wood",Y*.54f,U*2.81f);
  Scale(f,0,1,.81f,.8f,1,0);
  var h=Set("Comet","Haze","Jade",Y*.36f-Z*.34f,V(1.87f,1,3.86f));
  Fade(h,0,.3f,.23f,1,.7f,1,1,0);
  var r=Set("SeedCurl","Crescent","Thread",Y*.41f,U*.52f,V(28,7,0));Fade(r,0,.31f,.12f,.96f,.85f,.94f,1,0);
  for(int i=0;i<9;i++){
    var a=Rad(2.4f*i); var p=a*.19f+Y*.48f;
    Flit("Tail"+i,i%3==0?"Blade":"Petal","Plum",p,p-Z*Rand(.48f,1.74f)+a*.28f,.23f,.34f,i*.035f,.69f+i*.038f);
  }End();
  Start("SeedCarried",2.4f,true);
  var glow=Set("Heart","Soft","Amber",O,U*.57f,X*23);Fade(glow,0,.32f,.5f,.68f,1,.32f);
  for(int j=0;j<3;j++){
    float a=j*.187f;var spark=Set("Mote"+j,"Dust","Thread",O,U*.079f);
    Move(spark,(a,V(-.126f+.087f*j,.04f,-.031f)),(a+.52f,V(-.09f+.084f*j,.26f,-.05f)));
    Scale(spark,0,0,a+.017f,0,a+.27f,1,a+.52f,0,1,0);
  }End();
  Start("SeedReady",.43f);Wind("Clasp","Ring","Thread",O,.05f,.46f,0,.81f,.95f,X*74);
  Sprinkle(6,O,"Blade","Jade",.43f,.42f,.24f,0,1);Hush("ClaspFlash",O,.97f,"Amber",0,.19f,1);End();
  Start("Dodge",.28f);
  for(int j=0;j<4;j++){
   var p=V((j%2==0?1:-1)*Rand(.14f,.36f),.17f+j*.155f,-.09f);
   var a=Set("Wake"+j,"Dash",j==2?"Jade":"Thread",p,V(1.6f,.27f,1),V(j*27,90,0));
   Move(a,(0,p),(.35f,p-Z*.77f),(1,p-Z*1.09f));Scale(a,0,0,.23f,1,.65f,.94f,1,.43f);Fade(a,0,0,.28f,.82f,1,0);
  }
  for(int j=0;j<6;j++)Flit("Drift"+j,"Blade","Plum",Y*.21f,V(Rand(-.58f,.58f),.13f,Rand(-1.61f,-.62f)),.27f,.24f,.034f*j,.83f+j*.031f);End();
  var vapor=new Cloth();vapor.Surf(34,2,(t,u)=>{
    float radius=Sin(PI*t)*.026f;
    vapor.Point(V(.049f*Sin(t*PI*2.37f)+(u-.5f)*2*radius,t*.38f,.042f*Cos(t*PI*2)),u,t,11,new Color(1,.99f,.86f,Sin(PI*t)));
  });vapor.Bake("Steam");
  Start("Drink",.85f);Hush("Herbs",Y*.128f,.86f,"Amber",.06f,.27f,.79f,.54f);
  for(int i=0;i<3;i++){
   float t=i*.132f;
   var a=Set("Steam"+i,"Steam","Thread",O,U*(1+i*.15f),V(13,29*i,4-i*5));
   Move(a,(t,X*(i-1)*.084f),(.53f+t,Y*.24f+X*(i-1)*.171f));Fade(a,t,0,t+.12f,.9f,t+.53f,0);
  }Sprinkle(7,O,"Dust","Jade",.4f,.52f,.149f,.29f,1);End();
  Start("Pickup",.48f);Wind("Thread","Hem","Amber",Y*.11f,.69f,.13f,0,.6f);
  Sprinkle(7,O,"Dust","Thread",.49f,1.21f,.244f,.01f,1,true);Hush("Gather",O,1.03f,"Amber",.48f,.69f,1);End();
 }}
