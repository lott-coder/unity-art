using UnityEngine;
using static UnityEngine.Mathf;
public static partial class Loom {
 static void Twig(Cloth g,Vector3 a,Vector3 b,float w,float r,int tile=12,int n=10){
  Vector3 dir=(b-a).normalized,side=Vector3.Cross(dir,Abs(dir.z)>.8f?Y:Z).normalized,up=Vector3.Cross(dir,side);
  g.Surf(4,n,(t,u)=>{float q=u*2*PI,sz=Lerp(w,r,t)*(1+.06f*Cos(5*q+t*2))*(t==0?1.09f:1);
   g.Point(Vector3.Lerp(a,b,t)+sz*(side*Cos(q)+up*Sin(q)),u,1-t,tile);},true);
 }
 static void Pearl(Cloth g,Vector3 at,Vector3 size,int tile,int n=9){
  g.Surf(6,n,(t,u)=>{float a=(t-.5f)*3.13f;g.Point(at+Vector3.Scale(size,Rad(u*2*PI)*Cos(a)+Y*Sin(a)),u,1-t,tile);},true);
 }
 static void Blade(Cloth g,Vector3 p,Vector3 direction,Vector3 up,float w,float b,bool petal,int detail){
  var side=Vector3.Cross(direction,up).normalized;up=Vector3.Cross(side,direction).normalized;
  Vector3 F(float t,float s){
    float f=Sin(t*PI)*.98f+.015f;
    float width=w*Pow(f,petal?.62f:.91f)*(petal?(.55f+.93f*t):1);
    float curl=petal?(t*t*.26f+f*.13f*s*s-.063f*t*Cos(s*PI*1.3f)):f*(.15f-.095f*Abs(s)+s*.095f*t);
    float serr=petal?1+.023f*Sin(t*9+s*3):1+.036f*Cos(t*PI*10);
    return p+direction*t+side*(s*width*serr+.13f*t*t*w)+up*(b*curl);
  }
  for(int face=0;face<2;face++)g.Surf(detail,6,(t,v)=>{
   float s=v*2-1;
   var col=Color.Lerp(petal?C("ffddd4"):C("ffda88"),Color.white,t);
   if(face==1)col*=new Color(.82f,.8f,.81f,1);
   g.Point(F(t,s),v,petal?t:1-t,petal?13:14,col);
  },face==0);
  if(!petal&&detail>6){
   for(int j=0;j<6;j++)Twig(g,F(j*.146f,0),F((j+1)*.146f,0),b*.011f,b*.009f,15,4);
   for(int j=1;j<5;j++)for(int i=-1;i<=1;i+=2)Twig(g,F(j*.15f,0),F(j*.15f+.16f,.78f*i),b*.005f,b*.002f,15,4);
  }
 }
 static void Blossom(Cloth g,Vector3 p,Vector3 n,float r,int detail){
  var face=Quaternion.LookRotation(n);Vector3 A=face*X,B=face*Y;n=n.normalized;
  Pearl(g,p-n*.056f*r,Vector3.one*(r*.229f),12);
  for(int i=0;i<5;i++){
   float q=i*PI*.4f+.32f; Vector3 d=Sin(q)*A+Cos(q)*B;
   Blade(g,p-n*.12f*r,(d*.48f+n*.12f)*r,n,r*.144f,r*.43f,false,5);
   Blade(g,p,(d*(.95f+.06f*Sin(q*2))+n*(.035f+.13f*Sin(q*3)))*r,n,r*.42f,r,true,detail);
  }
  Pearl(g,p+n*.085f*r,U*(r*.134f),15);
  for(int j=0;j<(detail>6?17:7);j++){
   float k=j*2.4f; Vector3 d=A*Cos(k)+B*Sin(k);
   Vector3 end=p+(d*(.114f+j*.014f)+n*(.27f+.075f*Sin(k*4.5f)))*r;
   Twig(g,p+n*r*.051f,end,.015f*r,.009f*r,15,4);Pearl(g,end,U*.032f*r,15,5);
  }
 }
 static void Botany(){
  var g=new Cloth();
  Vector3 a=V(.122f,.052f,.083f),b=V(.231f,.143f,.045f),c=V(.345f,.158f,.102f),d=V(.486f,.262f,.031f),e=V(.638f,.255f,.122f);
  Vector3 f=V(.251f,.281f,.096f),h=V(.186f,.394f,.122f),j=V(.532f,.374f,-.012f),k=V(.641f,.462f,.048f),l=V(.428f,.099f,.082f),m=V(.532f,.12f,.14f);
  void Line(Vector3 x,Vector3 y,float w,float r){
   Twig(g,x,y,w,r);Pearl(g,x,U*w*1.1f,12);
   Vector3 dx=(y-x).normalized;var rim=Vector3.Cross(dx,Z).normalized;
   for(int i=-1;i<=1;i++){
    var o=(rim*(.89f+.065f*i)-Z*.18f).normalized;
    Twig(g,x+w*o,x*.26f+y*.74f+o*(r*.71f+w*.29f),w*.047f,r*.022f,15,4);
   }
   for(int i=0;i<5;i++){var s=Vector3.Lerp(x,y,.24f+i*.12f);var w0=Lerp(w,r,.24f+i*.12f);Pearl(g,s-Z*w0*.96f+rim*Sin(i*1.7f)*.24f*w0,V(w0*.13f,w0*.063f,w0*.047f),15,5);}
  }
  Line(O,a,.033f,.026f);Line(a,b,.026f,.02f);Line(b,c,.02f,.016f);Line(c,d,.016f,.01f);Line(d,e,.01f,.003f);
  Line(b,f,.012f,.009f);Line(f,h,.009f,.003f);Line(d,j,.008f,.006f);Line(j,k,.006f,.002f);Line(c,l,.009f,.005f);Line(l,m,.005f,.003f);
  foreach(Vector3 p in new[]{a,b,c,d,e,f,l,j}){
   Blade(g,p,V(.119f,-.045f+.028f*Sin(p.x*49),.039f),-Z,.036f,.14f,false,14);Blade(g,p,V(-.065f*Cos(p.x*37),.105f,.063f),Y-Z,.037f,.14f,false,14);
  }
  g.Bake("Branch");
  var small=new Cloth();
  foreach(var pair in new[]{(O,a),(a,b),(b,c),(c,d),(d,e),(b,f),(f,h),(d,j),(j,k),(c,l),(l,m)}){
    Twig(small,pair.Item1,pair.Item2,Max(.009f,.027f-.034f*pair.Item1.x),.011f,12,5);
    Blade(small,pair.Item2,V(.081f,-.034f,.05f),Y-Z,.034f,.115f,false,4);
  }small.Bake("Shoot");
  small=new Cloth();foreach(Vector3 p in new[]{b,d,e,h,k,m}){
   var n=V(.13f*Cos(p.x*22),.72f,-1).normalized;
   for(int i=0;i<5;i++){var dir=Quaternion.LookRotation(n)*Rad(0);float q=i*PI*.4f;dir=Quaternion.LookRotation(n)*(X*Sin(q)+Y*Cos(q));Blade(small,p,dir*.097f,n,.041f,.1f,true,4);}
   Pearl(small,p+n*.013f,U*.021f,15,6);
  }small.Bake("Wild");

  var flowers=new Cloth();
  foreach(var item in new[]{(b,.102f),(d,.134f),(e,.077f),(h,.093f),(k,.062f),(m,.072f)}){
   var dir=V(.46f*Sin(item.Item1.x*24),.48f+.36f*Sin(item.Item1.y*33),-.9f);
   Blossom(flowers,item.Item1+dir.normalized*.022f,dir,item.Item2,11);
  }
  flowers.Bake("Orchard");
  g=new Cloth();Blossom(g,O,Y,.5f,8);g.Bake("Flower");
  g=new Cloth();Blade(g,O,Z,Y,.23f,1,false,12);g.Bake("Sapling");
  for(int i=1;i<=3;i++){
   g=new Cloth();
   g.Surf(80,5,(t,v)=>{
    float u=Pow(Sin(.002f+t*3.137f),.57f);
    var d1=Rad((t-.5f)*(1.47f+i*.286f));var p=d1*((1.49f+i*.21f)-(1-v)*u*(.19f+.16f*i));
    g.Point(p+Y*(.38f*t-.19f+v*.12f*Sin(t*PI)),t,v,9,new Color(1,1,1,u));});
   g.Bake("Silk"+i);
  }
 }
 static GameObject Branch(string id, Vector3 p,float s,Vector3 ang,GameObject par=null){
  var n=Node(id,par);n.transform.localPosition=p;n.transform.localScale=U*s;n.transform.localEulerAngles=ang;
  bool far=root.name=="RootBridge" ||root.name=="Purify"||id=="Flowering1"||id=="Flowering2";
  Set("ApricotWood",far?"Shoot":"Branch","Wood",O,U,O,n);Set("SixFlowers",far?"Wild":"Orchard","Wood",O,U,O,n);return n;
 }
}
