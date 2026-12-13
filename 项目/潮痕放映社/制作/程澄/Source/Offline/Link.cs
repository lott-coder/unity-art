using UnityEngine;
using UnityEditor;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Tide.Stage;
using Object=UnityEngine.Object;
public partial class Press {
 public static void Link(){
  var root=new GameObject("Screen test").transform;
  var env=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Environment/Prefabs/DawnScreen.prefab"));
  var air=env.GetComponent<Animation>();
  var pack=ScriptableObject.CreateInstance<StageAssets>();
  pack.prefabs=Directory.GetFiles("Assets/VFX/Prefabs","*.prefab").Select(p=>AssetDatabase.LoadAssetAtPath<GameObject>(p.Replace('\\','/'))).ToArray();
  var fx=new StageEffects(pack,root);
  var h=new StageActor(root,AssetDatabase.LoadAssetAtPath<GameObject>(path+"ChengCheng.prefab"),"ChengCheng",0,new Vector3(0,0,-2.5f),20);
  var en=new StageActor(root,AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Enemies/ScreenWhale.prefab"),"ScreenWhale",5,new Vector3(0,0,2.5f),180);
  var skins=root.GetComponentsInChildren<SkinnedMeshRenderer>();
  var meshes=skins.Select(sm=>{var o=new GameObject("sample");var m=new Mesh();o.transform.SetParent(sm.transform,false);o.AddComponent<MeshFilter>().sharedMesh=m;o.AddComponent<MeshRenderer>().sharedMaterials=sm.sharedMaterials;sm.enabled=false;return m;}).ToArray();
  var cam=new GameObject("Lens").AddComponent<Camera>();cam.nearClipPlane=.05f;cam.farClipPlane=210;cam.allowMSAA=true;
  cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.032f,.067f,.129f);
  cam.fieldOfView=38;cam.transform.position=new Vector3(5.46f,1.56f,-5.52f);cam.transform.LookAt(new Vector3(.19f,1.12f,-.43f));
  var rt=new RenderTexture(1280,720,24){antiAliasing=2};cam.targetTexture=rt;
  var tex=new Texture2D(1280,720,TextureFormat.RGB24,false);StageEffects.Effect shot=null;
  var dynamicSkin=new Dictionary<SkinnedMeshRenderer,Mesh>();
  var log=new List<string>();int[] beats={60,93,150};int idx=0;var map=h.Root.GetComponentsInChildren<Transform>().Where(t=>t.name!="sample").ToDictionary(t=>t.name);
  h.Sample("BattleIdle",0,0);var left=map["Foot.L"].position;var right=map["Foot.R"].position;
  var lf=map["Foot.L"].TransformPoint(0,.16f,.018f);var rf=map["Foot.R"].TransformPoint(0,.16f,.018f);
  float max=0,mxtoe=0;int worst=0;int[] start={202,272,350,444};string[] atk={"Draw","Heavy","Project","Draw"};int[] release={130,170,240,130};int[] touch={340,485,540,340};int[] duration={685,830,1070,685};
  for(int i=0;i<=500;i++){
   float t=i*1000f/60;
   if(air&&air.clip)air.clip.SampleAnimation(env,Mathf.Repeat(t*.001f,air.clip.length));
   if(idx<3){
    int b=beats[idx],p=idx==0?0:beats[idx-1];float f=(i-p)/(float)(b-p);
    if(!en.Reacting(t))en.Sample("M53_"+(idx+1),f*800,t,65);
    if(!h.Reacting(t)){
     if(b-i<=11)h.Sample("Parry",0,t,145);else h.Sample("BattleIdle",t,t,100,true);
    }
    if(f>=.625f){
     if(shot==null)shot=fx.Fly("EnemyTicket");
     shot.Span(en.Cast,h.Reel);shot.Sample(420*(f-.625f)/.375f);
    }
    if(i==b){
     var before=h.Reel;h.React("Parry",t,465,35);h.Reacting(t);var at=h.Reel;
     log.Add("Parry "+t+" ms    before "+before.ToString("F4")+"  after 35ms "+at.ToString("F4")+"   displacement_mm "+Vector3.Distance(at,before)*1000);
     fx.Release(shot);shot=null;fx.Burst("Parry",at,t,en.Hit-at);fx.Return("Rebound",at,en.Hit,t);
     en.React(idx==2?"ParryEnd":"ParryMid",t,idx==2?680:150,17);idx++;
    }
   }else{
    if(!en.Reacting(t))en.Sample("Idle",t,t,85,true);
    int a=System.Array.FindLastIndex(start,v=>i>=v);
    float local=a>=0?(i-start[a])*1000f/60:0;
    if(i==456){h.React("Hit",t,420,30);fx.Release(shot);shot=null;log.Add("Interrupt Draw 200 ms -> Hit 30 ms");}
    if(!h.Reacting(t)){
     if(a>=0&&local<duration[a]&&i<456){
      h.Sample(atk[a],local,t);
      if(local>=release[a]&&local<touch[a]+100){
       if(shot==null)shot=fx.Fly(a==0||a==3?"Whip":a==1?"HeavyWhip":"RedCast");
       var spot=a==2?h.Reel:h.Film;shot.Span(spot,en.Hit);shot.Sample(local-release[a]);
       if(local>=touch[a]&&local<touch[a]+16.66667f){
        log.Add(atk[a]+" contact "+local+" ms span_m "+Vector3.Distance(spot,en.Hit)+" start "+spot.ToString("F3")+" end "+en.Hit.ToString("F3"));
        en.React("Hit",t,360,40);fx.Burst(a==1?"HeavyHit":"Hit",en.Hit,t,Vector3.back);
       }
      }else if(shot!=null){fx.Release(shot);shot=null;}
     }else h.Sample("BattleIdle",t,t,100,true);
    }
   }
   fx.Advance(t);
   float shift=Mathf.Max(Vector3.Distance(left,map["Foot.L"].position),Vector3.Distance(right,map["Foot.R"].position));
   if(shift>max){max=shift;worst=i;}
   mxtoe=Mathf.Max(mxtoe,Vector3.Distance(lf,map["Foot.L"].TransformPoint(0,.16f,.018f)),Vector3.Distance(rf,map["Foot.R"].TransformPoint(0,.16f,.018f)));
   if(i%3==0&&i<=180)log.Add(t.ToString("F1")+" ms  reel "+h.Reel.ToString("F4")+"  hip "+map["Hips"].position.ToString("F4")+" ankle_mm "+shift*1000);
   for(int j=0;j<skins.Length;j++){skins[j].BakeMesh(meshes[j]);meshes[j].RecalculateBounds();}
   foreach(var sm in root.GetComponentsInChildren<SkinnedMeshRenderer>()){
    if(skins.Contains(sm))continue;
    if(!dynamicSkin.TryGetValue(sm,out var mesh)){
     mesh=new Mesh();var o=new GameObject("capture");o.transform.SetParent(sm.transform,false);o.AddComponent<MeshFilter>().sharedMesh=mesh;o.AddComponent<MeshRenderer>().sharedMaterials=sm.sharedMaterials;sm.enabled=false;dynamicSkin.Add(sm,mesh);
    }
    sm.BakeMesh(mesh);mesh.RecalculateBounds();
   }
   if(i==0)cam.Render();cam.Render();RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,1280,720),0,0,false);tex.Apply(false);
   File.WriteAllBytes(dest+"sync/"+i.ToString("D4")+".jpg",tex.EncodeToJPG(95));
  }
  log.Add("maxAnkle_mm "+max*1000+" at frame "+worst+"  toeProbe_mm "+mxtoe*1000);
  File.WriteAllLines(dest+"bridge.txt",log);
  RenderTexture.active=null;cam.targetTexture=null;rt.Release();
 }
}
