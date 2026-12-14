using UnityEngine;
using static UnityEngine.Mathf;
public static partial class Loom{
 static void Spray(string key,int number,float radius,float altitude,float start,float end){
  var g=new Cloth();
  for(int j=0;j<number;j++){
   var ang=Rand(-PI,PI);var d=Rad(ang);var q=Quaternion.Euler(Rand(12,89),Rand(-180,180),Rand(0,359));
   var center=d*Rand(.68f,1.11f)+Y*Rand(-.15f,.22f);
   float s=Rand(.021f,.077f);int index=j%6==0?0:j%11==0?2:1;
   g.Surf(1,1,(t,u)=>g.Point(center+q*(X*(u-.5f)+Y*(t-.5f))*s,u,t,index));
  }g.Bake(key);
  var cloud=Set(key,key,"Plum",O,U);
  float l=end-start;
  Move(cloud,(start,Y*.12f),(start+.54f*l,Y*altitude),(end,Y*(altitude*.63f)+Z*.53f));
  Scale(cloud,start,.44f,start+.19f*l,radius*.38f,start+.59f*l,radius*.83f,end,radius);
  Spin(cloud,(start,O),(start+l*.49f,V(6,29,9)),(end,V(-7,48,-8)));
  Fade(cloud,start,0,start+.25f*l,1,start+.73f*l,.9f,end,0);
 }
 static void Home(){
  Start("RootBridge",1.0f);
  for(int i=0;i<7;i++)for(int s=-1;s<=1;s+=2){
   var p=V(s*1.16f,.077f,i+.48f);var a=Branch("Bough"+i+"_"+s,p,1.12f,V(-18,-67*s+(s<0?180:0),18));
   float t=i*.087f+(s<0?.022f:0); Scale(a,t,0,t+.136f,1,t+.21f,.96f,t+.392f,0);
   Flit("Loosen"+i+"_"+s,"Bloom","Plum",p,p+X*.18f*s+Y*.31f+Z*.76f,.56f,.39f,t+.05f,t+.4f);
  }
  var tip=Set("Vein","Glint","Thread",O,V(2.49f,1,1.4f));Move(tip,(0,Y*.12f),(.16f,Y*.12f+Z*1.06f),(.325f,Y*.12f+Z*3.5f),(.49f,Y*.12f+Z*5.9f),(.65f,Y*.12f+Z*7),(1,Y*.12f+Z*7));Fade(tip,0,0,.13f,1,.58f,.83f,.69f,0);End();
  Start("VeinReturn",2.18f);
  for(int i=0;i<3;i++){
   var g=Set("Helix"+i,"Bloom","Plum",O,U*.57f,X*27);var track=new (float,Vector3)[13];
   for(int j=0;j<=12;j++){float t=j/12f;track[j]=(t,Y*(.24f+4*t)+Rad(i*2.094f+t*6.78f)*(.21f+1.36f*Sin(PI*t)));}
   Move(g,track);Scale(g,0,0,.32f,1,.85f,.89f,1,0);
   for(int j=0;j<9;j++){
    var a=Set("Trace"+i+"_"+j,"Dust","Amber",track[j+1].Item2,U*.29f,X*19);
    float t=(j+1)/12f;Scale(a,t,0,t+.053f,1,t+.201f,0);
   }
  }Hush("Gather",Y*4.18f,3.2f,"Glow",.71f,.91f,1);End();
  Start("OfferingAura",68/30f);
  var aura=Set("ApricotLight","Soft","Glow",Y*.056f,U*.52f,X*22);
  Fade(aura,0,0,.21f,.36f,.38f,.56f,.71f,.29f,.999f,.46f,1,0);
  for(int j=0;j<7;j++){
   Vector3 a=Rad(2.4f*j);
   Flit("Gold"+j,"Dust","Thread",a*.062f,a*.105f+Y*Rand(.16f,.34f),.028f,.025f,j*.098f,j*.098f+.41f);
  }End();
  Start("OfferingRise",1.04f);
  var pos=V(.023882f,1.17217f,.495153f);
  var n=Node("Lift");Move(n,(0,pos),(.21f,pos+Y*.17f),(.49f,pos+Y*.69f+Z*.12f),(.82f,pos+Y*1.82f+Z*.42f),(1,pos+Y*2.61f+Z*.68f));
  var pit=Set("Kernel","Kernel","Wood",O,U,O,n);
  Scale(pit,0,1,.49f,1.16f,.81f,.77f,1,0);
  var a1=Set("Pulse","Soft","Amber",Y*.05f,U*.68f,X*22,n);Fade(a1,0,.32f,.58f,.69f,.82f,.93f,1,0);
  for(int i=0;i<8;i++)Flit("Stamen"+i,"Petal","Plum",pos+Y*.09f,pos+Y*(.63f+i*.12f)+Rad(i*2.4f)*.47f,.24f,.113f,.13f+i*.033f,.64f+i*.049f);End();
  Start("ManmanBloom",3.48f);
  Spray("WakePetals",180,10,4,.01f,.8f);Spray("TownPetals",260,18,7,.12f,.88f);Spray("RidgePetals",384,31,8,.24f,1);
  for(int j=0;j<3;j++)Wind("Halo"+j,"Hem","Amber",Y*(.47f+j*.66f),.68f,11+j*7,.063f+j*.109f,.62f+j*.15f,.43f,X*(4-j*3));
  for(int j=0;j<19;j++){
   var d=Rad(2.4f*j);float t=.07f+(j%3)*.099f;
   Flit("Apricot"+j,"Bloom","Plum",Y*.54f+d*2,d*Rand(16,29)+Y*Rand(-.49f,6.87f),Rand(4f,8.3f),Rand(1.08f,2.1f),t,.74f+.12f*(j%3));
  }End();
 }
}
