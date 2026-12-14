// Offline study runner for an empty Built-in project. Never put this in a game.
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using System;
using System.IO;
using System.Collections.Generic;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using Object=UnityEngine.Object;
public class HearthStudy{
 const float Tau=2*PI;
 string folder=Path.GetFullPath(Application.dataPath+"/../out");
 System.Random rng;
 float R(float x=0,float y=1)=>x+(y-x)*(float)rng.NextDouble();
 float Pick()=>R()<.5f?-1:1;
 V P(float x,float y,float z)=>new V(x,y,z);
 V X=V.right,Y=V.up,Z=V.forward;
 V Circle(float a)=>new V(Cos(a),0,Sin(a));
 Color C(string c,float k=1){if(!ColorUtility.TryParseHtmlString("#"+c,out var a))throw new Exception(c);return a*k;}
 Color Choose(string[] cols)=>C(cols[rng.Next(cols.Length)]);
 int room;
 static readonly Vector2 uv0=new Vector2(0,0),uv1=new Vector2(1,0),uv2=new Vector2(1,1),uv3=new Vector2(0,1);
 class Batch{
  public List<V> pts=new List<V>(),norm=new List<V>();public List<Color> cols=new List<Color>();
  public List<Vector2> tex=new List<Vector2>();public List<int> tris=new List<int>();
  public Mesh mesh;public GameObject go;
  public Batch(string name,Material mat,int layer){
    go=new GameObject(name,typeof(MeshFilter),typeof(MeshRenderer));go.layer=layer;
    mesh=new Mesh(){indexFormat=IndexFormat.UInt32};
    go.GetComponent<MeshFilter>().sharedMesh=mesh;
    go.GetComponent<MeshRenderer>().sharedMaterial=mat;
  }
  public void Clear(){pts.Clear();norm.Clear();cols.Clear();tex.Clear();tris.Clear();}
  public void Upload(){mesh.Clear();mesh.SetVertices(pts);mesh.SetNormals(norm);mesh.SetColors(cols);mesh.SetUVs(0,tex);mesh.SetTriangles(tris,0);mesh.RecalculateBounds();}
  public void A(V v,V n,Color c,Vector2 uv){pts.Add(v);norm.Add(n);cols.Add(c);tex.Add(uv);}
  public void Q(V a,V b,V c,V d,V n,Color col,float kind){
    int i=pts.Count;col.a=kind;A(a,n,col,uv0);A(b,n,col,uv1);A(c,n,col,uv2);A(d,n,col,uv3);
    tris.Add(i);tris.Add(i+1);tris.Add(i+2);tris.Add(i);tris.Add(i+2);tris.Add(i+3);
  }
 }
 Batch map,actors,fx,spell;
 void Quad(V a,V b,V c,V d,V n,Color col,int mode=0)=>map.Q(a,b,c,d,n,col,mode);
 void Block(V center,V size,Color col,int mode=0,float yaw=0,float tilt=0){
   var rot=Quaternion.Euler(0,yaw,tilt);
   V x=rot*X*(size.x*.5f),y=rot*Y*(size.y*.5f),z=rot*Z*(size.z*.5f),o=center;
   Quad(o-x-y-z,o+x-y-z,o+x+y-z,o-x+y-z,-z.normalized,col,mode);
   Quad(o-x-y+z,o+x-y+z,o+x+y+z,o-x+y+z,z.normalized,col,mode);
   Quad(o-x-y-z,o-x-y+z,o-x+y+z,o-x+y-z,-x.normalized,col,mode);
   Quad(o+x-y-z,o+x-y+z,o+x+y+z,o+x+y-z,x.normalized,col,mode);
   Quad(o-x+y-z,o+x+y-z,o+x+y+z,o-x+y+z,y.normalized,col,mode);
   Quad(o-x-y-z,o+x-y-z,o+x-y+z,o-x-y+z,-y.normalized,col,mode);
 }
 void Box(float x,float y,float z,float a,float b,float d,string c,int m=0,float ang=0,float slope=0)=>Block(P(x,y,z),P(a,b,d),C(c),m,ang,slope);
 void Pole(V a,V b,float width,Color color,int mode=1,float top=.92f,int cuts=7){
   var n=(b-a).normalized;V u=V.Cross(n,Abs(n.x)>.8f?Z:X).normalized,v=V.Cross(n,u);
   Func<int,V> q=j=>width*(u*Cos(j*Tau/cuts)+v*Sin(j*Tau/cuts));
   for(int i=0;i<cuts;i++){
    V s=q(i),t=q(i+1);
    Quad(a+s,a+t,b+t*top,b+s*top,(s+t).normalized,color,mode);
    Quad(b,b+s*top,b+t*top,b,n,color*1.09f,mode);
   }
 }
 void Rock(V p,float w,float h,float d,Color color,int mode=2,int cuts=7){
   float start=R(0,Tau);var s=P(w,h,d);V offset=P(.13f,.69f,.05f);
   Func<int,V> q=i=>V.Scale(s,Circle(start+i*Tau/cuts));
   for(int i=0;i<cuts;i++){
     V a=q(i),b=q(i+1),u=a*.74f+V.Scale(offset,s),v=b*.74f+V.Scale(offset,s);
     Quad(p+a,p+b,p+v,p+u,((a+b).normalized+Y*.38f).normalized,color*R(.83f,1.03f),mode);
     Quad(p+u,p+v,p+h*Y,p+h*Y,((a+b).normalized*.31f+Y).normalized,color*R(.96f,1.12f),mode);
     Quad(p+a,p+b,p-Y*h*.55f,p-Y*h*.55f,((a+b).normalized-Y).normalized,color*.72f,mode);
   }
 }
 void Band(V center,float radius,float width,Color c,int mode=5,int cuts=80,float start=0,float arc=Tau){
   V prev=center+Circle(start)*radius;
   for(int j=1;j<=cuts;j++){V b=center+Circle(start+arc*j/cuts)*radius;Pole(prev,b,width,c,mode,1,4);prev=b;}
 }
 void Particle(V o,V x,V y,Color c,float alpha){fx.Q(o-x-y,o+x-y,o+x+y,o-x+y,-Z,c,alpha);}
 void Dot(V o,float s,Color c,float a=1)=>Particle(o,X*s,Y*s,c,a);
 void Pool(V o,float w,float d,Color c,float a)=>Particle(o,X*w,Z*d,c,a);
 V hero,orb;
 Texture2D awake,blink;
 Texture2D Person(bool shut=false){
   string[] art={
    "          oo",
    "         oggo        oo",
    "       oooyygoooo   oayo",
    "      odddeyyyyyooooahyo",
    "     odettttteettyyaaho",
    "     odttttttttteaaaao",
    "    odtttttctcctaeeto",
    "   odeeeeettttttteeedo",
    "  oodddgGGGGGGGGGGggdo",
    " odddegYYYYYgggggggYYggo",
    "odddettcccccccccccttttteeo",
    " oooooobbbnnnbnnnnnnooooo",
    "      onbbrsrsrhhhbrno",
    "      onrsrsnhphhshnno",
    "      onbsrhphhoohphno",
    "     oonbrphhhhnohhno",
    "    oebnrbshhhhnohhno",
    "    otnbbrsppshhhhrho",
    "  oodtobbrsshsshhhsoo",
    " oyygogobbrsssssssoo",
    " ogggroyRRRRRrrRro",
    " obbbyoRYyyyyyyYRro",
    " oybbgoorrRRRRRrrroooo",
    " ogbbygetteggGgeeooyRrooo",
    " oggbygdtttYgcttebooyyyRrooo",
    " obbbbodettygctteeboorrRYyyro",
    "  oobboeetygotctdggo   oorrro",
    "     oggggygggGGgyygo    ooo",
    "     ooohhoeectttohoo",
    "      oohhodctctedoo",
    "     odettttctcttteo",
    "    odeettttecttttteo",
    "   oddeeeeteeettteeeo",
    "    oggggggoooggggggo",
    "     obbbo   obbbo",
    "     ogggo   ogggo",
    "     obnbo   obnbbo",
    "    obbrbo   obbrbro",
    "    ooooOO   oOOOOOo",
    ""
   };
   var colors=new Dictionary<char,string>{{'o',"211829"},{'O',"191825"},{'n',"341D2D"},{'b',"653533"},{'r',"A44129"},{'s',"E1874A"},{'p',"FFAB69"},{'h',"FFE6AF"},{'g',"B27035"},{'G',"FFE395"},{'y',"FFC64C"},{'Y',"FFF098"},{'R',"F54E29"},{'d',"172743"},{'e',"155272"},{'t',"19938F"},{'c',"65D4B5"},{'a',"FFF5DE"}};
   var tex=new Texture2D(32,40,TextureFormat.RGBA32,false);tex.filterMode=FilterMode.Point;tex.wrapMode=TextureWrapMode.Clamp;
   for(int y=0;y<40;y++)for(int x=0;x<32;x++){
      var row=art[y];char key=x>0&&x<=row.Length?row[x-1]:' ';
      if(shut&&x>=16&&x<=17&&y>=14&&y<=16)key=y==16?'n':'h';
      if(!shut&&x==17&&y==14)key='a';
      tex.SetPixel(x,39-y,colors.TryGetValue(key,out string c)?C(c):Color.clear);
   }
   tex.Apply();File.WriteAllBytes(Path.Combine(folder,shut?"MicaBlink.png":"Mica.png"),tex.EncodeToPNG());return tex;
 }
 void Traveller(){
    hero=room==2?P(-1.65f,-.007f,-.25f):room==1?P(-.57f,-.002f,.03f):P(-.84f,.005f,-.1f);
    float step=.054f;V p=hero-X*(14*step)-Y*step;
    actors.Q(p,p+X*step*32,p+X*step*32+Y*step*40,p+Y*step*40,-Z,Color.white,3);
 }
 Vector4[] lamps=new Vector4[8],tones=new Vector4[8];
 int num;
 void Lamp(V p,float range,string hue,float strength){
   lamps[num]=new Vector4(p.x,p.y,p.z,1/(range*range));
   tones[num++]=C(hue,strength);
 }
 void Road(){
   string[] stones=room==0?new[]{"AB9270","CEB785","A28F72","857A63","B0956B"}:room==1?new[]{"5A6578","65738C","58667C","5F6979","717F9A"}:new[]{"77708B","857B89","837891","656380","998F8F"};
   Box(0,-.34f,6,45,.52f,34,room==0?"51462E":"25233B");
   for(int z=-10;z<31;z++){
    float a=-13+R(-.8f,0);
    while(a<14){
     float k=R(.72f,1.77f),h=R(-.025f,.001f);
     if(room>0||Abs(a+.5f*k-1.6f*Sin(z*.26f))<R(1.6f,2.85f))
       Block(P(a+.5f*k,h-.15f,z*.69f),P(k-.029f,.30f,.67f),Choose(stones),room==1?7:2,R(-.6f,.6f));
     a+=k;
    }
   }
 }
 void Tuft(V a,float length,Color c,int count=6){
   for(int j=0;j<count;j++){
     float h=R(.4f,1.23f)*length;
     V d=Circle(R(0,Tau)),b=a+d*R(0,.18f),l=V.Cross(d,Y)*h*R(.066f,.2f);
     V v=b+(Y+d*.4f)*h*.59f;
     Quad(b-l*.22f,b+l*.22f,v+l,v-l,(Y*.5f-d).normalized,c*.72f,4);
     V tip=b+(Y*R(.53f,.99f)+d*1.1f)*h;
     Quad(v-l,v+l,tip,tip,(Y-d*.27f).normalized,c*R(.75f,1.33f),4);
   }
 }
 void Foliage(V o,float size){
   for(int i=0;i<32;i++){
      V a=o+P(R(-1,1),R(-.28f,.42f),R(-1,1))*size;
      float r=R(.18f,.59f)*size;
      Rock(a,r,r*.7f,r*1.1f,C(R()<.22f?"B6C947":"42974B",R(.55f,1.17f)),4,5);
   }
   for(int i=0;i<115;i++){
     V a=o+P(R(-1.32f,1.32f),R(-.61f,.09f),R(-1.15f,1.15f))*size;
     V u=Circle(R(0,Tau))*R(.035f,.128f)*size,v=V.Cross(u,Y)+Y*R(-.23f,.05f);
     Quad(a-u,a+v,a+u,a-v,(Y+u).normalized,C(R()<.35f?"A7CF4B":"469446",R(.7f,1.36f)),4);
   }
 }
 void Tree(float x,float z,float r,float h,bool leaf=true){
   V o=P(x,-.18f,z);V top=o+Y*h+X*R(-.85f,.85f);
   Pole(o,top,r,C("533B34"),1,.57f,10);
   for(int j=0;j<9;j++){
     V d=Circle(j*Tau/9);
     Pole(o+d*r*R(1.4f,2.4f),o+d*.44f*r+Y*R(.71f,2.21f)*r,.41f*r,C("5F4732"),1,.65f);
     Pole(o+d*.95f*r,top+d*r*.55f,.069f*r,C(R()<.5?"8F6740":"352E32"),1,.28f,4);
   }
   for(int j=0;j<4;j++){
     V f=V.Lerp(o,top,R(.43f,.75f)),end=f+Circle(R(0,Tau))*R(1,3.5f)+Y*R(.95f,2.73f);
     Pole(f,end,r*.46f,C("4D3932"),1,.22f);
     if(leaf&&j<2 && !(end.x>1.3f && end.z<5f))Foliage(end,1.43f);
   }
 }
 void Forest(){
   Road();
   for(int j=0;j<40;j++)Tree(R(-14,14),R(8.2f,22),R(.18f,.49f),R(7,14),j<5);
   foreach(var q in new V[]{P(-5.8f,.73f,-1),P(-3.81f,.68f,3.6f),P(5.61f,.81f,3.95f),P(7,.57f,4.2f),P(-1.83f,.39f,7.2f),P(3.65f,.37f,7.9f),P(-7,.66f,4.2f),P(6,.72f,-2)})Tree(q.x,q.z,q.y,9.3f);
   // Breaks in an overhead canopy give real occlusion to both ground and air.
   for(int j=0;j<32;j++){
     float x=R(-7,12),z=R(-2,13);if(x>1.6f&&x<9.6f&&z>-2f&&z<5.6f)continue;
     Foliage(P(x,R(6.42f,8.45f),z),R(1,2.1f));
   }
   Foliage(P(-4.7f,4.2f,1),1.39f);Foliage(P(5.95f,4.92f,4.2f),1.35f);
   for(int i=0;i<500;i++){
     float z=R(-5.4f,13),x=R(-10,10);float d=Abs(x-Sin(z*.385f)*1.55f);if(d<R(2.1f,3.18f))continue;
     float r=R(.31f,1.03f);V a=P(x,-.16f,z);
     Rock(a,r,r*.72f,r*.81f,C(i%4==0?"586052":"55813A",R(.56f,1.08f)));
     Tuft(a+Y*(r*.54f),R(.21f,.76f),C(R()<.3f?"92BF41":"518F48"));
   }
   for(int j=0;j<970;j++){
     float z=R(-5,9),x=R(-7.5f,7.5f);V p=P(x,.005f,z);float d=Abs(x-Sin(z*.386f)*1.54f);
     if(d<1.8f){
       if(R()<.46f)Block(p,P(.16f,.014f,.07f),C(R()<.6f?"F1A835":"986032"),4,R(0,180));
       continue;
     }
     Tuft(p,R(.19f,.56f),C(R()<.36f?"BBCA44":"65BC50"));
     if(R()<.43f){
      V top=p+Y*R(.2f,.83f);
      Pole(p,top,.013f,C("63943D"),1,.68f,4);
      Block(top,P(.12f,.078f,.12f),C(R()<.33f?"FFAD25":"FFEEB5",1.12f),4);
     }
   }
   // A small roofed wayside shrine among stone steps.
   for(int j=0;j<6;j++)Block(P(1.35f,.06f+j*.135f,4.7f+j*.53f),P(4.44f,.16f,.56f),C("968871"),2);
   Box(1.45f,.36f,8,5,.8f,3,"655B40",2);
   foreach(int side in new[]{-1,1}){
     Box(1.46f+1.02f*side,2,7.2f,.24f,2.72f,.24f,"8F4224",1);
     Box(1.46f+1.02f*side,.9f,7.2f,.39f,.45f,.41f,"484132",2);
     Box(1.46f+.9f*side,3.42f,7.2f,2.11f,.21f,1.12f,"3F5039",1,0,-side*18);
   }
   Box(1.45f,2.97f,7.2f,3.4f,.19f,.31f,"A04625",1);
   Box(1.45f,2.49f,7.2f,.36f,.68f,.36f,"FFB541",5);
   for(int k=0;k<13;k++){
     float u=k/12f;V a=P(.43f+2.04f*u,2.91f-.33f*Sin(u*PI),7.06f);
     if(k!=6)Pole(a,a-Y*(k%3==0?.41f:.07f),.027f,C("BB8336"));
     if(k%3==0&&k!=6)Block(a-Y*.36f,P(.115f,.27f,.05f),C("FFF9C6"));
     if(k<12)Pole(a,P(.43f+2.04f*(u+1/12f),2.91f-.33f*Sin((u+1/12f)*PI),7.06f),.025f,C("FFDA63"));
   }
   for(int j=0;j<18;j++){
     float x=Pick()*R(2,5.8f),z=R(-4,2),h=R(.2f,.48f);V p=P(x,.1f,z);
     Pole(p,p+Y*h,.08f,C("F8DE96"));Rock(p+Y*h,h*.66f,h*.46f,h*.66f,C("DE3617"),4);
   }
   // Hide the end of the path behind rising banks of moss.
   for(int j=0;j<58;j++){
      float x=R(-16,16),z=R(12.7f,22.8f);
      Rock(P(x,-.72f,z),R(1.3f,3.8f),R(2.8f,5.2f),R(1.23f,2.7f),C(R()<.5f?"395641":"335657"),4);
   }
   for(int j=0;j<22;j++){
      V c=P(R(-10,12),R(4.03f,6.3f),R(10,17));Foliage(c,R(1.2f,2.8f));
   }
   for(int s=-1;s<=1;s+=2){
      V a=P(s<0?-2.73f:3.65f,.05f,4.04f);
      Pole(a,a+Y*.96f,.15f,C("656551"),2,1,5);
      Pole(a+Y*.94f,a+Y*1.06f,.38f,C("6C754F"),2,1,5);
      Pole(a+Y*1.06f,a+Y*1.44f,.213f,C("FFAD37",1.61f),5,1,4);
      Pole(a+Y*1.44f,a+Y*1.82f,.49f,C("6C863C"),2,.13f,5);
      for(int j=0;j<4;j++){
         V b=a+Circle(j*PI/2)*.235f;Pole(b+Y,b+Y*1.51f,.045f,C("554A30"));
      }
      Lamp(a+Y*1.2f,2,"FF8F2F",1.08f);
   }
   Lamp(P(1.45f,2.41f,6.85f),3,"FF9936",1.6f);
 }
 void Window(V a,float w,float h,float value){
   Block(a,P(w+.16f,h+.18f,.13f),C("2C2031"),1);
   Block(a-Z*.08f,P(w,h,.055f),C("FFAA3F",value*.68f),5);
   for(int j=-1;j<=1;j++)Block(a+P(w*j*.31f,0,-.124f),P(.046f,h,.055f),C("704035"),1);
   for(int j=0;j<2;j++)Block(a+P(0,h*(.22f-j*.48f),-.14f),P(w,.047f,.045f),C("522B30"),1);
   Block(a+P(0,-h*.54f,-.12f),P(w+.38f,.1f,.35f),C("B67746"),1);
 }
 void House(float x,float z,float w,float h,string wall,string roof,bool sign){
   float u=w*.5f;
   Box(x,h*.5f,z+2,w,h,4,wall);
   Box(x,.32f,z-.08f,w+.14f,.66f,.24f,"54485B",2);
   Box(x,h-.54f,z-.04f,w,.24f,.27f,"4B3035",1);
   for(int j=-2;j<=2;j++)Box(x+j*(w*.242f),h*.5f,z-.12f,.125f,h,.17f,"653836",1);
   for(int j=0;j<3;j++)Box(x,j*2.32f+.22f,z-.09f,w,.15f,.22f,"50313B",1);
   Box(x,1.03f,z-.18f,.98f,2.06f,.13f,"432635",1);
   for(int j=0;j<6;j++)Box(x-.39f+j*.156f,1,z-.27f,.11f,2,.035f,"7F4934",1);
   Window(P(x,1.55f,z-.29f),.58f,.48f,1.11f);
   for(int j=0;j<2;j++)Box(x,.07f+j*.13f,z-.41f,1.5f-j*.16f,.14f,.82f-j*.24f,"92746A",2);
   for(int s=-1;s<=1;s+=2){
     Window(P(x+s*u*.55f,1.25f,z-.23f),w*.209f,1.06f,1.61f);
     if(h>3.94f)Window(P(x+s*u*.48f,3.48f,z-.23f),w*.187f,1.13f,R()<.77f?1.44f:.15f);
     for(int j=0;j<5;j++)Box(x+s*u*.58f+(j-2)*.18f,.77f,z-.58f,.12f,R(.13f,.36f),.12f,"758553",4);
     Box(x+s*u*.55f,.62f,z-.6f,w*.23f,.22f,.37f,"874331",1);
     if(h>4.4f)Box(x+s*w*.31f,4.65f,z-.2f,w*.36f,.12f,.14f,"55343B",1,0,s*30);
   }
   // Triangular gable, eave beams and staggered slate.
   Quad(P(x-u,h,z),P(x+u,h,z),P(x,h+u*.69f,z),P(x,h+u*.69f,z),-Z,C(wall));
   Box(x,h+u*.28f,z-.08f,.14f,u*.78f,.19f,"553531",1);
   foreach(int s in new[]{-1,1}){
      float l=(u+.48f);
      Box(x+s*l*.5f,h+(u-l*.5f)*.69f,z+1.8f,l*1.23f,.21f,5.1f,roof,1,0,-34.6f*s);
      Box(x+s*l*.5f,h+(u-l*.5f)*.69f,z-.8f,l*1.28f,.2f,.23f,"9D614A",1,0,-34.6f*s);
      for(int j=0;j<10;j++)
        Box(x+s*l*j*.1f,h+(u-l*j*.1f)*.69f+.13f,z+1.9f,.13f,.11f,5.22f,"69445A",1);
   }
   Box(x+.33f*w,h+.62f,z+.6f,.59f,2.16f,.61f,"906058",2);
   Box(x+.33f*w,h+1.59f,z+.6f,.83f,.24f,.83f,"493343",2);
   if(!sign)return;
   for(int i=0;i<13;i++){
      float a=x+(i-6)*(w/14);
      var hue=C(i%2==0?(x<0?"AB222D":"134F64"):(x<0?"EA9447":"55A595"));
      Quad(P(a-w/28,2.89f,z-.14f),P(a+w/28,2.89f,z-.14f),P(a+w/28,2.39f,z-1.33f),P(a-w/28,2.39f,z-1.33f),(Y-Z*.5f).normalized,hue);
      Block(P(a,2.26f,z-1.33f),P(w/14,.27f,.05f),hue,0);
   }
   for(int s=-1;s<=1;s+=2){
     V a=P(x+s*w*.39f,1.84f,z-1.43f);
     Pole(a,a+Y*.65f,.027f,C("472036"));
     Rock(a,.21f,.23f,.21f,C("FF8E22",2.7f),5);
     Block(a-Y*.13f,P(.28f,.1f,.28f),C("8D371B"));
   }
   Lamp(P(x,1.72f,z-1.86f),5.55f,"FF9431",2.69f);
 }
 void Street(){
   Road();
   for(int j=0;j<7;j++){
      House((j-3)*4.5f+R(-.7f,.7f),14+R(0,3),4.25f,R(4.6f,8.3f),"705073","3E2E50",false);
   }
   House(-7.25f,6.64f,4.5f,6.77f,"DFA379","4E4D67",false);
   House(-2.15f,8.56f,5.3f,5.92f,"C9B78F","6B4B69",true);
   House(4.8f,9.86f,4.66f,6.33f,"AA826E","864854",false);
   House(-4.76f,2.4f,5.33f,5.52f,"DDA17A","533C63",true);
   House(4.97f,4.28f,5.84f,5.09f,"D8B790","7D414C",true);
   House(8.35f,.18f,3,6,"A08470","62506D",false);
   for(int j=0;j<5;j++){
     Box(.76f,.052f+j*.115f,4.29f+j*.47f,4.74f,.12f,.482f,"6D6375",2);
   }
   for(int i=0;i<21;i++){
     float t=i/20f;
     V a=P(Lerp(-5,5,t),4.8f-1.76f*Sin(PI*t),2.95f+t);
     V b=P(Lerp(-5,5,t+.05f),4.8f-1.76f*Sin(PI*(t+.05f)),3+t);
     Pole(a,b,.026f,C("271829"));
     if(i%2==1){
      Pole(a,a-Y*.18f,.022f,C("432C2C"));
      Pole(a-Y*.44f,a-Y*.16f,.12f,C(i%4==1?"FF802C":"FFD176",2),5);
      Block(a-Y*.44f,P(.21f,.06f,.21f),C("781F30"));
     }
   }
   // Bronze hanging fish above the steep alley.
   V sign=P(2.46f,2.17f,2.23f);
   Pole(sign+Y*.75f-Z*.15f,sign+Y*.75f+Z*2.5f,.048f,C("723D2C"));
   for(int j=-1;j<=1;j+=2)Pole(sign+X*(.24f*j)+Y*.3f,sign+Y*.79f,.018f,C("B7854B"));
   Block(sign,P(1.04f,.68f,.17f),C("B38040"),1);
   Block(sign-Z*.104f,P(.94f,.58f,.08f),C("154255"),1);
   Rock(sign-Z*.195f,.236f,.14f,.055f,C("FFC369",1.17f),5);
   Block(sign+X*.255f-Z*.19f,P(.158f,.158f,.05f),C("FFCD66",1.09f),5,0,45);
   Block(sign-X*.126f+Y*.04f-Z*.256f,V.one*.063f,C("172638"));
   for(int j=0;j<62;j++){
      V a=P(Pick()*R(4.38f,6.4f),.02f,R(-3.6f,.63f));
      Tuft(a,R(.24f,.62f),C("478D74"));
   }
   for(int j=0;j<13;j++){
     float x=Pick()*R(3.9f,6.9f),z=R(-4,.9f);
     if(Abs(x)<4.8f&&z>-.56f)continue;
     V o=P(x,.01f,z);float h=R(.52f,1.17f),r=R(.27f,.52f);
     Pole(o,o+Y*h,r,C("874F39"),1,1,12);
     for(int a=0;a<3;a++)Pole(o+Y*h*(.1f+.4f*a),o+Y*h*(.18f+.4f*a),r*1.035f,C("423846"),2,1,12);
   }
   foreach(int s in new[]{-1,1}){
     V p=P(s*(s>0?3.28f:3.04f),0,s*.55f-.1f);
     Pole(p,p+2.78f*Y,.074f,C("312234"));
     Pole(p,p+.28f*Y,.23f,C("42364C"));
     Pole(p+2.45f*Y,p+2.98f*Y,.16f,C("FFD073",2.27f),5,1,6);
     Pole(p+2.98f*Y,p+3.22f*Y,.33f,C("403143"),1,.07f);
     Pole(p+2.39f*Y,p+2.47f*Y,.26f,C("533544"));
     Lamp(p+2.6f*Y,5.3f,"FF9B42",3.23f);
   }
 }
 void Ruins(){
   Road();
   for(int j=0;j<6;j++)Block(P(.4f,.09f+j*.16f,4.2f+j*.55f),P(10.46f,.185f,.55f),C("887986"),2);
   Box(0,.46f,10,20,1,6,"767283",2);
   for(int j=0;j<20;j++){
     float x=R(-14,14),z=R(10,19);V a=P(x,.05f,z);Pole(a,a+Y*R(3,11),R(.37f,1.15f),C("534463"),2);
   }
   for(int side=-1;side<=1;side+=2){
     for(int k=0;k<5;k++){
       V a=P(side*(k==0?5.6f:5.1f-.54f*k),k>=3?.92f:0,k*3.04f-1.83f);
       Block(a+Y*.23f,P(1.73f,.46f,1.8f),C("817381"),2);
       float end=k==1?3.2f:k==2?5.8f:7;
       for(int j=0;j<end;j++){
         V b=a+Y*(.48f+j*.96f);
         Pole(b,b+Y*.94f,.6f,C("878192",R(.71f,1.09f)),2,.98f,12);
         if(j%3==0)Pole(b+Y*.08f,b+Y*.25f,.66f,C("AC864E"),2,1,12);
       }
       if(k==2||k==3){
        Block(a+Y*(Ceil(end)*.96f+.52f),P(1.65f,.39f,1.63f),C("C5AB80"),2);
        for(int j=0;j<9;j++)Block(a+P((j-4)*.122f,4.75f,-.68f),P(.119f,R(2.63f,3.65f),.06f),C(j%8==0?"CC843D":"82183C"));
       }
     }
     V root=P(side*2.69f,.92f,8);
     for(int j=0;j<5;j++)
       Block(root+Y*(j*.62f+.32f),P(.91f,.6f,.96f),C("817592"),2);
     for(int i=0;i<58;i++){
       float x=side*R(3.3f,7),z=R(-4,5);V o=P(x,.01f,z);float r=R(.1f,.44f);
       Rock(o,r,r*R(.7f,1.46f),r,C("625D72"));Tuft(o,r*1.25f,C("414761"));
     }
     V flame=P(side*3.36f,.19f,3.85f);
     Pole(flame,flame+Y,.28f,C("95827E"),2);
     Pole(flame+Y,flame+1.44f*Y,.27f,C("B0884F"),2,1.92f);
     Rock(flame+Y*1.39f,.27f,.48f,.27f,C("53CBFF",2),5);
     Lamp(flame+Y*1.82f,5.8f,"44CBFF",2.86f);
   }
   V center=P(0,4.04f,8);
   for(int j=0;j<19;j++){
     float t=(j+.5f)*PI/19;
     Block(center+P(2.69f*Cos(t),2.69f*Sin(t),0),P(.91f,.416f,1.1f),C("847892",R(.79f,1.18f)),2,0,t*Rad2Deg);
     Block(center+P(2.19f*Cos(t),2.19f*Sin(t),-.47f),P(.08f,.34f,.09f),C("E2A558"),2,0,t*Rad2Deg);
   }
   for(int s=-1;s<=1;s+=2){
     for(int k=0;k<4;k++){
       V a=P(s*4.56f,1.12f+k*.58f,.579f);
       Block(a,P(.35f,.35f,.07f),C("AC8043"),2,0,45);
       Block(a-Z*.048f,P(.19f,.19f,.07f),C("63AAD8",1.08f),5,0,45);
     }
     for(int j=0;j<5;j++){
       V a=P(4.02f*s,(j%2==0?3.46f:3.31f)+.058f*j,3.54f);
       Block(a+X*(s*(j-2)*.16f),P(.28f,.28f,.05f),C("E5B35F"),2,0,45);
     }
   }
   for(int j=0;j<3;j++)Band(P(.1f,.014f,0),2.93f+.14f*j,.027f,C("AA885B"),2);
   for(int j=0;j<16;j++)Block(P(.1f,.02f,0)+Circle(j*Tau/16)*2.95f,P(.3f,.036f,.28f),C("CAB27B"),2,45-j*22.5f);
 }
 float flash;
 void Magic(float t){
    flash=SmoothStep(0,1,Clamp01((t-.48f)*3.5f))*(1-SmoothStep(0,1,Clamp01((t-.74f)*5)));
    float drive=.085f+.32f*SmoothStep(0,1,Clamp01((t-.06f)*1.9f))*(1-SmoothStep(0,1,Clamp01((t-.77f)*4.5f)))+flash*.64f;
    float a=Tau*t;
    orb=P(.66f-.66f*Cos(a),2.15f-.51f*Sin(a),1.39f+.31f*Cos(a));
    Shader.SetGlobalVector("_Src",orb);
    flux.transform.position=orb;flux.intensity=drive*5.31f;
    var save=map;map=spell;
    float r=.168f+drive*.722f;
    Color citrus=C("FF862B",.68f+drive*1.63f),star=C("FFD372",1.13f+drive*1.37f);
    Rock(orb,r*.32f,r*.51f,r*.32f,star,5,9);
    for(int m=0;m<3;m++){
      int seg=48;
      var rot=Quaternion.Euler(m*52-20,0,m==1?54:-28+Sin(a)*19);
      for(int j=0;j<seg;j++){
        float j0=j*Tau/seg+a*(m==0?1:-1);
        V s=orb+rot*Circle(j0)*r*(1+m*.22f),b=orb+rot*Circle(j0+Tau/seg)*r*(1+m*.22f);
        if(j%16<12)Pole(s,b,(j%16+2)*.0022f,citrus,5,1,4);
        if(j%8==2)Block(s,V.one*(j%16==2?.115f:.067f),star,5,45,45);
      }
    }
    Band(P(orb.x,.025f,orb.z),r*1.7f,.013f,citrus*.64f,5);
    if(t>.62f&&t<.93f){
      float v=(t-.62f)/.31f;
      for(int k=0;k<8;k++)Band(P(.84f,.045f,1.2f),1.05f+2.22f*Sqrt(v),.021f*Sin(v*PI),citrus*Sin(v*PI),5,16,k*PI/4+v*.27f,.59f);
    }
    map=save;
    Dot(orb-Z*.35f,r*1.83f,citrus,2.24f);
    Dot(orb-Z*.31f,r*.75f,star,2.65f);
    for(int j=0;j<113;j++){
      float phase=Repeat(t*2+R(),1);float q=R(0,Tau);
      V u=Circle(q)*R(.35f,1.67f)+Y*R(-.83f,1.13f);
      V tip=orb+u*r*(.48f+1.47f*phase);
      Particle(tip,X*.026f,u*.034f+Y*.017f,citrus,Sin(phase*PI));
    }
 }
 void Atmos(float t){
    float a=t*Tau;
    Pool(hero+Y*.034f,.59f,.29f,C("201222"),.81f);
    if(room==0) {
       for(int j=0;j<49;j++){
          float k=Repeat(R()+t,1),q=a*3+R(0,Tau);
          V u=P(R(-5.6f,5)+Sin(q)*.67f,(1-k)*6,R(-2,6.1f));
          Particle(u,P(.064f*Cos(q),.035f,.025f),P(.04f*Sin(q),.054f*Sin(2*q),.05f),C(j%4==0?"FF9C24":"F5E76F"),.93f);
       }
    }
    if(room==0||room==2){
      for(int j=0;j<191;j++){
       float q=R(0,Tau);V o=P(R(-8,8),R(.14f,6),R(-3,8));
       o+=P(.43f*Sin(a+q),Cos(a+q)*.49f,.5f*Cos(a*2+q));
       float size=R(.008f,.043f);
       Dot(o,size,C(room==0?"FFDE63":"94ACFF",2),.52f+.44f*Sin(q+a*2));
      }
    }
    if(room==1){
      for(int j=0;j<1660;j++){
         float u=Repeat(R()+t*RCount(j),1);
         V v=P(R(-8,8)-u*1.4f,(1-u)*9,R(-4,10));
         Particle(v,X*R(.007f,.016f),P(.028f,.175f,.004f),C("AED7FF"),R(.10f,.46f));
      }
      for(int j=0;j<196;j++){
         float u=Repeat(R()+t*4,1);
         Pool(P(R(-7,7),.014f,R(-5,4)),u*.24f,u*.24f,C("AAD0E4"),-.56f*(1-u));
      }
      for(int j=0;j<num;j++){
        V v=lamps[j];if(j>=3)Dot(v-Z*.23f+Y*.1f,.79f,C("FF891E",1.78f),2.21f);
      }
    }
 }
 int RCount(int i)=>i%3+5;
 Camera main,dirCam,aux,mirrorCam;
 Light flux;
 Material worldMat,lens;
 RenderTexture sunRT,pointRT,mirrorRT;
 RenderTexture RT(int w,int h,int depth=24,RenderTextureFormat f=RenderTextureFormat.ARGBHalf){
   var rt=new RenderTexture(w,h,depth,f){wrapMode=TextureWrapMode.Clamp,filterMode=FilterMode.Bilinear};rt.Create();return rt;
 }
 Camera MakeCam(string name,V pos,V look,int mask){
    Camera c=new GameObject(name).AddComponent<Camera>();c.enabled=false;c.transform.position=pos;c.transform.LookAt(look);
    c.cullingMask=mask;c.fieldOfView=26;c.clearFlags=CameraClearFlags.SolidColor;c.nearClipPlane=.07f;c.farClipPlane=65;
    c.backgroundColor=new Color(.18f,.26f,.35f,45);c.useOcclusionCulling=false;c.allowHDR=true;
    return c;
 }
 Matrix4x4 VP(Camera c)=>c.projectionMatrix*c.worldToCameraMatrix;
 void F(string name,float v)=>Shader.SetGlobalFloat("_"+name,v);
 void ColorSet(string name,Color c)=>Shader.SetGlobalVector("_"+name,c);
 string Tag=>new[]{"forest","rain","ruin"}[room];
 void Start(int n){
   room=n;num=0;rng=new System.Random(131+n);
   Array.Clear(tones,0,8);Array.Clear(lamps,0,8);
   map.Clear();actors.Clear();
   if(room==0)Forest();if(room==1)Street();if(room==2)Ruins();Traveller();
   map.Upload();actors.Upload();
   V key=(n==0?P(.82f,1,.18f):P(-.48f,.8f,.67f)).normalized;
   F("Room",n);Shader.SetGlobalVector("_L",key);
   ColorSet("Ambient",n==0?C("83B4BB",.62f):n==1?C("6592ED",.56f):C("9184D5",.52f));
   ColorSet("Mist",n==0?C("8ACFA8",.68f):n==1?C("444280",.59f):C("61467F",.83f));
   ColorSet("Key",n==0?C("FFEBA5",1.63f):n==1?C("80A6EB",.45f):C("9BA6FF",.69f));
   main.backgroundColor=n==0?new Color(.45f,.68f,.53f,40):n==1?new Color(.075f,.098f,.21f,40):new Color(.37f,.22f,.54f,40);
   dirCam.transform.position=key*30+Z*3;dirCam.transform.LookAt(Z*3);
   dirCam.orthographic=true;dirCam.orthographicSize=12;dirCam.targetTexture=sunRT;dirCam.aspect=1;
   F("State",1);dirCam.Render();
   Shader.SetGlobalMatrix("_SunVP",VP(dirCam));Shader.SetGlobalTexture("_SunZ",sunRT);
   Shader.SetGlobalVectorArray("_Lanterns",lamps);
   Shader.SetGlobalVectorArray("_Tints",tones);
   Shader.SetGlobalTexture("_PointZ",pointRT);
   Shader.SetGlobalTexture("_Mirror",mirrorRT);
   Debug.Log("Hearth "+Tag+" triangles "+map.tris.Count/3);
 }
 void Frame(float t,string file,int width=1280,string option=""){
   worldMat.mainTexture=(Abs(t-.29f)<.014f||Abs(t-.82f)<.012f)?blink:awake;
   rng=new System.Random(200+room);fx.Clear();spell.Clear();
   F("Tick",t*Tau);F("Glow",option=="bloom"?0:1);F("Air",option=="shafts"?0:1);
   F("DOF",option=="dof"?0:1);F("AO",option=="ao"?0:1);
   F("WithShadow",option=="shadow"?0:1);F("Rim",option=="rim"?0:1);F("Reflection",option=="wet"?0:1);
   F("Pigment",option=="raw"?0:option=="unlit"?-1:1);
   flux.intensity=0;
   if(room==2)Magic(t);
   Atmos(t);
   spell.Upload();fx.Upload();
   ColorSet("Flux",flux.color*(option=="light"?0:flux.intensity));F("LightSize",room==2?flux.range:0);
   for(int j=0;j<8;j++){
     float flicker=room==1?1+.14f*Sin(t*Tau*3+j)+.07f*Sin(t*Tau*7+j*2):1;
     litTones[j]=option=="lamp"?Vector4.zero:tones[j]*flicker;
   }
   Shader.SetGlobalVectorArray("_Tints",litTones);
   if(room==2){
      aux.cullingMask=option=="caster"?256:768;
      aux.transform.position=orb;aux.transform.LookAt(hero+Y*.51f);
      aux.targetTexture=pointRT;aux.fieldOfView=132;aux.aspect=1;
      F("State",2);aux.Render();Shader.SetGlobalMatrix("_PointVP",VP(aux));
   }
   if(room==1){
     mirrorCam.targetTexture=mirrorRT;mirrorCam.aspect=16f/9f;
     F("State",3);mirrorCam.Render();Shader.SetGlobalMatrix("_OtherVP",VP(mirrorCam));
   }
   F("State",0);
   int height=width*9/16;
   var shot=RT(width,height);var soft=RT(width/3,height/3,0);var wide=RT(width/9,height/9,0);var output=RT(width,height,0,RenderTextureFormat.ARGB32);
   main.targetTexture=shot;main.aspect=16f/9f;main.Render();
   Graphics.Blit(shot,soft,lens,0);Graphics.Blit(soft,wide,lens,1);
   lens.SetTexture("_Soft",soft);lens.SetTexture("_Wide",wide);Graphics.Blit(shot,output,lens,2);
   var tex=new Texture2D(width,height,TextureFormat.RGB24,false);
   RenderTexture.active=output;tex.ReadPixels(new Rect(0,0,width,height),0,0,false);tex.Apply(false);
   File.WriteAllBytes(Path.Combine(folder,file+".png"),tex.EncodeToPNG());
   Object.DestroyImmediate(tex);RenderTexture.active=null;main.targetTexture=null;
   foreach(var rt in new[]{shot,wide,soft,output}){rt.Release();Object.DestroyImmediate(rt);}
 }
 Vector4[] litTones=new Vector4[8];
 Material Mat(string name){var s=Shader.Find("Lab/"+name);if(s==null||ShaderUtil.ShaderHasError(s))throw new Exception("Check shader "+name);return new Material(s);}
 void Test(){
   if(!File.Exists(Path.GetFullPath(Application.dataPath+"/../Study.flag")))throw new Exception("Run in fresh lab only");
   EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
   Lightmapping.giWorkflowMode=Lightmapping.GIWorkflowMode.OnDemand;
   Directory.CreateDirectory(folder);
   Debug.Log("Hearth "+Application.unityVersion+" "+QualitySettings.activeColorSpace+" "+SystemInfo.graphicsDeviceName+" "+SystemInfo.graphicsDeviceType);
   worldMat=Mat("Hearth");awake=Person();blink=Person(true);worldMat.mainTexture=awake;lens=Mat("Lens");
   map=new Batch("Stones and timber",worldMat,8);actors=new Batch("Mica",worldMat,9);
   fx=new Batch("Air",Mat("Flurry"),10);spell=new Batch("Sun knots",worldMat,11);
   main=MakeCam("Main",P(0,5.55f,-15),P(0,1.02f,0),3840);
   dirCam=MakeCam("Leaf shadow",Y*20,V.zero,768);
   aux=MakeCam("Spell cast",Y*4,V.zero,768);
   aux.backgroundColor=dirCam.backgroundColor=new Color(80,80,80,80);
   mirrorCam=MakeCam("Wet mirror",P(0,-5.55f,-15),P(0,-1.02f,0),768);
   flux=new GameObject("Orb source").AddComponent<Light>();
   flux.type=LightType.Point;flux.range=8.5f;flux.color=C("FF8C33");
   sunRT=RT(2048,2048,24,RenderTextureFormat.RFloat);pointRT=RT(1024,1024,24,RenderTextureFormat.RFloat);
   mirrorRT=RT(896,504);
   for(int i=0;i<3;i++){
     Start(i);float phase=i==2?98f/144:.125f;
     Frame(phase,Tag);
     string[][] tests={new[]{"raw","shafts","dof","ao"},new[]{"lamp","wet","bloom"},new[]{"light","shadow","caster","rim","unlit"}};
     foreach(string opt in tests[i])Frame(phase,Tag+"-"+opt,1280,opt);
     if(i==2){Frame(.02f,"dim");Frame(79/144f,"rise");Frame(121/144f,"fall");Frame(80/144f,"early");Frame(80/144f,"early-caster",1280,"caster");Frame(118/144f,"late");Frame(118/144f,"late-caster",1280,"caster");}
     if(File.Exists(Path.Combine(folder,"full.flag"))){
       for(int j=0;j<=144;j++)Frame(j/144f,Tag+j.ToString("D3"),960);
     }
   }
   Debug.Log("Hearth done");
 }
 public static void Run(){new HearthStudy().Test();}
}