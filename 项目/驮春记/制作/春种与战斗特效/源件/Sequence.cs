using UnityEngine;
using UnityEditor;
using System.IO;
using System.Linq;
using static UnityEngine.Mathf;
using Obj=UnityEngine.Object;
public static partial class Sample{
 static void KeepOne(){
  while(all.Count>1){Obj.DestroyImmediate(all[1]);all.RemoveAt(1);}acts.Clear();
 }
 static void ScaleHaven(GameObject g,Vector3 point,Vector3 center,float radius){
  var size=Min(5.4f,.48f*radius);g.transform.localScale=V(size/5.4f,1,size/5.4f); Arena(g,center,radius,point,size);
 }
 static void Safety(){
  Clear();Size(1024,512); Floor(.32f); View(Y*19-.001f*Z,O);cam.orthographic=true;cam.orthographicSize=5.12f;Snap("Blank");
  var line=Guide("RecallGuide",-X*3.13f,X*3.13f,.85f,.5f);Snap("Radius");line.SetActive(false);
  var zero=Guide("RecallGuide",O,O,.85f,.36f);Snap("Zero");zero.SetActive(false);
  var path=Guide("Path_Lock",V(-4,0,1.77f),V(5.6f,0,1.77f),.92f,.63f);Arena(path,O,4.7f,O,0,new Vector4(-1,0,2.44f,1));Snap("Wall");path.SetActive(false);
  var shot=Guide("Path_Strike",Z*3,-Z*2,.78f,.999f);Snap("Live");shot.GetComponent<Animation>().clip.SampleAnimation(shot,.23f);Snap("Gone");shot.SetActive(false);
  foreach(var k in new[]{"Ice","Shock","Freeze"}){
   var g=Fx(k+"_Strike",O,1);Snap("Gone"+k);g.SetActive(false);
  }
  var s=Fx("WarmField",O,0);Snap("Warm0");s.GetComponent<Animation>().clip.SampleAnimation(s,4);Snap("Warm4");Clear();
  Floor(.32f);cam.orthographicSize=12.8f;Snap("Plain");var z=Fx("Freeze_Lock",X*8.36f,.61f);ScaleHaven(z,X*8.36f,O,10.5f);Snap("Band");Clear();
  Size(1600,900);GameView(seed);
  GroundAt("Xingxibu",V(3,0,31));
  Hero(O,"Idle").transform.Find("SeedCarried").gameObject.SetActive(false);
  Fx("WarmField",seed,.34f);Guide("RecallGuide",seed,O,.85f,.46f);
  int n=0;foreach(var p in new[]{V(-.1f,0,2f),V(-2.72f,0,3.64f),V(-.758f,0,3.76f)}){
   float dist=Vector3.Distance(p,Vector3.Project(p,seed));Debug.Log("Edge target "+n+++" distance "+dist);
   Enemy(p,"Hantuan");if(dist<=.85f){Fx("PreviewMark",p+Y*1.59f,.3f).transform.rotation=cam.transform.rotation;Fx("PreviewFoot",p,.3f);}
  }
  Snap("Edge");Clear();
  GroundAt("Xingxibu",V(3,0,31));GameView(-X*6,30,0);Hero(O,"Idle").transform.Find("SeedCarried").gameObject.SetActive(false);
  Guide("RecallGuide",-X*6,O,.85f,.61f);Fx("WarmField",-X*6,.11f);
  foreach(var e in new[]{("Keguan",-3f,.85f),("Xueque",-4.98f,.86f),("Hantuan",.58f,0f)}){
    Vector3 p=V(e.Item2,0,e.Item3);Enemy(p,e.Item1,"Idle",.31f,226);
    if(Vector3.Distance(p,X*Clamp(p.x,-6,0))<=.85f){
     Fx("PreviewMark",p+Y*1.67f,.45f).transform.rotation=cam.transform.rotation;Fx("PreviewFoot",p,.51f);
    }
  }
  Snap("Rule");Clear();
  FrameAudit();
 }
 static void FrameAudit(){
  Size(640,360);Floor(.22f);View(V(2.5f,5,-6),V(0,1,.68f),57);Snap("BG");
  foreach(string path in Directory.GetFiles("Assets/Resources/SpringFX","*.prefab")){
    string id=Path.GetFileNameWithoutExtension(path);if(id.EndsWith("_Lock")||id.EndsWith("_Track"))continue;
    var eff=Fx(id,O,0);var clip=eff.GetComponent<Animation>().clip;
    if(clip.wrapMode==WrapMode.Loop)Snap("Begin-"+id);
    clip.SampleAnimation(eff,.31f*clip.length);Snap("Middle-"+id);
    clip.SampleAnimation(eff,clip.length);Snap("End-"+id);
    clip.SampleAnimation(eff,.31f*clip.length);Snap("Replay-"+id);KeepOne();
  }
  Clear();
 }
 static void Clip(int start,int count,string tag,System.Action<float> paint,bool strip=false){
  Debug.Log("Sequence "+tag+" "+start);
  for(int i=0;i<count;i++){paint(i/30f);Snap("F"+(i+start).ToString("D4"),true);if(strip)KeepOne();else Clear();}
  Clear();
 }
 static void Reel(){
   Size(1152,648);
   GroundAt("Xingxibu",V(3,0,31));GameView(seed);
   Clip(0,120,"Recall",t=>{
    float z=Clamp01((t-2.3f)/.28f);
    var main=Hero(O,t<2.3f||t>=2.7f?"Idle":"Recall",t<2.3f?t/3:Clamp01((t-2.3f)/.4f));
    main.transform.Find("SeedCarried").gameObject.SetActive(false);
    if(t<2.3f){Fx("WarmField",seed,t/4);Guide("RecallGuide",seed,O,.85f,t/1.2f%1);}
    else if(z<1)Fx("Recall",Vector3.Lerp(seed,O,z),z,155.3f);
    foreach(var p in targets){
     var spot=p;
     if(p.x>0)spot+=X*Lerp(0,-2.15f,Clamp01((t-.18f)/1.3f));
     Enemy(spot,"Hantuan","Idle",t*.49f%1);
     bool hit=Vector3.Distance(spot,Vector3.Project(spot,seed))<=.85f;
     if(t<2.3f&&hit){Fx("PreviewMark",spot+Y*1.59f,t*.8f%1).transform.rotation=cam.transform.rotation;Fx("PreviewFoot",spot,t*.8f%1);}
     if(t>=2.3f&&t<2.48f&&hit)Fx("Contact",spot+Y*.75f-Z*.62f,(t-2.3f)/.18f);
    }
    var e=V(3.66f,0,3.37f);var target=e-X*6.7f;
    if(t<1.24f)Enemy(e,"Keguan");
    else if(t<2.69f){
      string mode=t<1.73f?"Track":t<2.46f?"Lock":"Strike";
      float v=Clamp01(mode=="Track"?(t-1.24f)/.49f:mode=="Lock"?(t-1.73f)/.73f:(t-2.46f)/.23f);
      var dest=target-Z*3;var yaw=Atan2((dest-e).x,(dest-e).z)*Rad2Deg;
      Enemy(mode=="Strike"?Vector3.Lerp(e,dest,SmoothStep(0,1,v)):e,"Keguan","Charge_"+mode,v,yaw);
      Guide("Path_"+mode,e,dest,.92f,v);
    }else Enemy(target-Z*3,"Keguan","Idle",.3f,-115);
   },true);
   GroundAt("Xingxibu",V(3,0,31));GameView(O,23,-15);
   Clip(120,45,"Brush",t=>{
    int stage=t<.34f?1:t<.68f?2:3;float v=Clamp01((t-(stage-1)*.34f)/(stage==3?.52f:.34f));
    Hero(O,"Brush"+stage,v);if(v<1)Fx("Brush"+stage,O,v);
    Enemy(Z*2.22f,"Keguan","Idle",t*.5f);
    var k=stage==3?"Peel":"Contact";float u=(v-.31f)*(stage==3?.52f:.34f)/(stage==3?.3f:.18f);if(u>=0&&u<1)Fx(k,Z*1.48f+Y*.82f,u);
   },true);
   GroundAt("Dongxingtai",V(-3,23,140));GameView(O,27,15);
   Clip(165,162,"Stag",t=>{
    var a=V(.7f,0,5.86f);var b=V(.75f,0,-.81f);var c=V(-.3f,0,4.53f);
    Hero(O,"Idle",t/3%1);
    if(t<2.64f){
     bool first=t<1.39f;float l=t-(first?0:1.39f),follow=first?.49f:.29f;
     string k=l<follow?"Track":l<follow+.67f?"Lock":"Strike";
     float u=Clamp01(k=="Track"?l/follow:k=="Lock"?(l-follow)/.67f:(l-follow-.67f)/.23f);
     Vector3 from=first?a:b,to=first?b:c,at=k=="Strike"?Vector3.Lerp(from,to,SmoothStep(0,1,u)):from;
     var deer=Enemy(at,"Shuangguan","Pounce"+(first?"1":"2")+"_"+k,u,first?180:-11);
     Guide("Path_"+k,from,to,1.18f,u);
     if(t>=1.25f&&t<1.55f)Fx("Peel",at+Y*1.61f-Z*.95f,(t-1.25f)/.3f);
    }else if(t<3.42f){
     Enemy(c,"Shuangguan","Break",Clamp01((t-2.64f)/.67f));if(t<3.36f)Fx("Break",c+Y*1.41f-Z*1.08f,(t-2.64f)/.72f);
    }else if(t<4.08f){
     Enemy(c,"Shuangguan","Wake",Clamp01((t-3.42f)/.56f));if(t<3.98f)Fx("Recoat",c+Y*1.14f,(t-3.42f)/.56f);
    }else{
     Enemy(c,"Shuangguan","Idle");Fx("Purify",c,(t-4.08f)/1.85f);
    }
   },true);
   GroundAt("Dongxingtai",V(-3,23,140));var pt=V(4.22f,0,4.52f);GameView(pt,38,22);float close=.88f+(10.5f+(pt-Z*3).magnitude-5.04f)/6.2f;
   Clip(327,114,"Freeze",t=>{
    Hero(O,"Idle",t/3%1);var mode=t<.49f?"Track":t<.49f+close?"Lock":"Strike";float u=Clamp01(mode=="Track"?t/.49f:mode=="Lock"?(t-.49f)/close:(t-.49f-close)/.15f);
    Enemy(pt,"Shuangguan","FrostRing_"+mode,u,214);if(t<.64f+close)ScaleHaven(Fx("Freeze_"+mode,pt,u),pt,Z*3,10.5f);
   },true);
   var vly=Get("Valleys/Xingxibu",O);var bridge=vly.transform.Find("MainBridge");
   bridge.gameObject.SetActive(true);vly.transform.Find("MainRoot").gameObject.SetActive(false);var anchor=bridge.Find("Woven");
   View(V(5,4.11f,5.47f),V(0,.52f,11.17f),48);
   Clip(441,45,"Bridge",t=>{
    anchor.localScale=V(1,1,SmoothStep(.01f,1,t/.65f));Hero(Z*6.97f,"Plant",Clamp01(t/.9f));
    if(t<1)Fx("RootBridge",anchor.position,t).transform.localScale=V(1,1,8f/7);
    Fx("WarmField",Z*6.99f,t/4);
   },true);
   Clip(486,122,"Offering",t=>Offer(t));
   Clip(608,104,"Manman",t=>Town(3.88f+t));
 }
 public static void Test(){Check();Safety();}
 public static void Video(){
  LightBox();Reel();
  GroundAt("Xingxibu",V(3,0,31));
  Clip(712,105,"Travel",t=>{
    if(t<.78f){
     View(V(-.81f,1.58f,-1.31f),Y*1.15f,42);var a=Hero(O,"Idle",t/3);
     Fx("SeedCarried",V(0,1.1f,-.36f),t/2.4f);
     if(t<.43f)Fx("SeedReady",V(0,1.1f,-.36f),t/.43f);
    }else if(t<1.63f){
     float u=(t-.78f)/.85f;var a=Hero(O,"Drink",u);var tea=a.GetComponentsInChildren<Transform>(true).First(z=>z.name=="Tea");
     View(V(.96f,1.69f,1.64f),Y*1.15f,42);Fx("Drink",tea.position,u);
    }else if(t<2.1f){
     float u=Clamp01((t-1.63f)/.28f);Hero(X*(u-.5f)*3.35f,"DodgeR",u);View(V(0,2.4f,-4.2f),Y*.84f);
     if(u<1)Fx("Dodge",X*(u-.5f)*3.35f,u,90);
    }else{
     float u=(t-2.1f)/1.4f;Hero(O,"PickUp",u);View(V(2.21f,1.66f,2.38f),Y*.77f);
     if(u>.19f&&u<.53f)Fx("Pickup",V(.22f,.47f,.44f),(u-.19f)/.34f);
    }
  },true);
  GroundAt("Xingxibu",V(3,0,31));GameView(O,32,8);
  Clip(817,105,"Warnings",t=>{
    Hero(O,"Idle",t/3%1);
    bool shock=t>1.57f;var s=t-(shock?1.57f:0);var delay=shock?1.12f:.82f;
    var m=s<.49f?"Track":s<.49f+delay?"Lock":"Strike";
    float u=Clamp01(m=="Track"?s/.49f:m=="Lock"?(s-.49f)/delay:(s-.49f-delay)/.15f);
    Enemy(Z*3.38f,shock?"Shibei":"Xueque",(shock?"Shock_":"Ice_")+m,u);
    if(s<.64f+delay)Fx((shock?"Shock_":"Ice_")+m,shock?Z*3.38f:O,u);
  },true);
  GroundAt("Xingxibu",V(3,0,31));View(V(2.4f,2.42f,-4.06f),Y*1.84f,53);
  Clip(922,66,"Vein",t=>{Hero(-X*1.12f,"Victory",t/2%1,93);Fx("VeinReturn",O,Min(1,t/2.18f));},true);
 }
 public static void Complete(){Test();Video();}
}
