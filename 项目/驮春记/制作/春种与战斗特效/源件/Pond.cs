using UnityEngine;
using static UnityEngine.Mathf;
public static partial class Loom{
 static void Outline(string k,string shape){
   bool lane=shape=="Path", frost=shape=="Freeze",route=k=="Route",strike=k=="Strike",track=k=="Track";
   Start(route?"RecallGuide":shape+"_"+k,strike?(lane?.23f:.15f):track?.49f:route?1.2f:.82f,route||track);
   float r=route?.85f:lane?1.18f:frost?5.4f:shape=="Ice"?1.45f:3.85f;
   float y=route?.062f:.076f;
   string signal=strike?"Ice":route?"Thread":"Tip";var anchor=Y*y;
   if(lane){
    const float L=6f;
    var span=Set("Span","Span",k+"Band",anchor,V(r,1,L));
    var near=Set("Near","Cap",k+"Cap",anchor,U*r,Y*180);
    var far=Set("Far","Cap",k+"Cap",anchor+Z*L,U*r);
    var hand=Set("Shuttle",route?"LeafFlat":"Glint",signal,O,route?V(.38f,1,.088f):V(1.8f,1,.021f),O,span);
    Move(hand,(0,O),(.5f,Z*.5f),(1,Z));
    Fade(hand,0,0,.09f,1,.91f,1,1,0);
    if(track)Fade(span,0,.85f,.5f,1,1,.85f);
   }else if(!frost){
    var plate=Set("Disk","Circle",k+shape,anchor,V(r,1,r));
    var hand=Set("Sweep","Hem",signal,Y*.001f,U*.76f,O,plate);
    if(strike)Fade(hand,0,1,.9999f,1,1,0);
    if(track){Scale(hand,0,.69f,.5f,.93f,1,.69f);Fade(hand,0,.2f,.5f,.75f,1,.2f);}
    else Scale(hand,0,strike?.15f:1,1,strike?.97f:.01f);
   }else{
    var fill=Set("Outside","FrostField",k+"Pack",anchor,U*r);
    var safe=Set("Thorns","Snowbank",k+"Haven",anchor,U*r);
    var hand=Set("Sweep","Hem",signal,anchor,U*r);
    if(track)Scale(hand,0,1.48f,.5f,1.08f,1,1.48f);
    else Scale(hand,0,strike?1.04f:1.86f,1,strike?2f:1.035f);
   }
   if(strike)foreach(Transform layer in root.transform)Fade(layer.gameObject,0,1,.9999f,1,1,0);
   End();
 }
 static void Ground(){
  foreach(string k in new[]{"Track","Lock","Strike"}){
   Dye(k+"Pack","Apricot",(k=="Track"?3100:k=="Lock"?3110:3120),k=="Track"?"b0442b55":k=="Lock"?"ba163e84":"79c9e9b0");
   foreach(string shape in new[]{"Path","Ice","Shock","Freeze"})Outline(k,shape);
  }
  Outline("Route","Path");
  Start("PreviewMark",1.25f,true);
  var icon=Set("FlowerDiamond","Mark","Stamp",O,U*.7f);
  Move(icon,(0,Y*.025f),(.5f,Y*.103f),(1,Y*.025f));End();
  Start("PreviewFoot",1.25f,true);
  for(int i=0;i<4;i++){
   var z=Set("Curl"+i,"Cheek","Jade",Y*.064f,U*.68f,Y*(i*90));
   Spin(z,(0,Y*(i*90)),(.5f,Y*(i*90+16)),(1,Y*(i*90)));
  } End();
  Start("WarmField",4,true);
  Set("Warmth","Circle","Warm",Y*.05f,U*3);
  var kernel=Set("ApricotPit","Kernel","Wood",Y*.56f,U*2.5f);
  Move(kernel,(0,Y*.56f),(.25f,Y*.638f),(.5f,Y*.56f),(.75f,Y*.638f),(1,Y*.56f));
  var light=Set("ApricotAura","Soft","Glow",Y*.59f,U*1.54f,X*30);Fade(light,0,.36f,.5f,.72f,1,.36f);
  var cup=Set("Blossom","Flower","Wood",Y*.15f,U*.83f);
  Spin(cup,(0,O),(.5f,Y*36),(1,O));
  for(int j=0;j<2;j++){
   var br=Branch("Cradle"+j,Y*.125f,.96f,Y*(j*162)+Z*6);
   Spin(br,(0,Y*(j*162)+Z*6),(.5f,Y*(j*162)+Z*12),(1,Y*(j*162)+Z*6));
  }
  for(int i=0;i<16;i++){
   float a=i*2.4f;var d=Rad(a);var f=Set("Flower"+i,i%3==0?"BloomFlat":"Feather","Leaf",Y*.072f+d*Rand(1,2.54f),U*Rand(.13f,.28f),Y*(a*Rad2Deg));
   var p=f.transform.localPosition; Move(f,(0,p),(.24f,p+Y*Rand(.02f,.14f)+X*.18f),(.54f,p+Z*.15f),(.79f,p+Y*.06f-X*.14f),(1,p)); 
  }
  for(int j=0;j<7;j++){
   var s=Set("Firefly"+j,"Dust","Thread",O,U*Rand(.055f,.124f));var a=Rad(j*2.4f)*Rand(.19f,.46f);
   float h=j/10f; Move(s,(h,a+Y*.18f),(h+.3f,a*.71f+Y*1.05f));Scale(s,(h),0,h+.08f,1,h+.3f,0,1,0);
  }
  End();
 }
}
