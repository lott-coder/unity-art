// Offline conversion only. Save native Unity assets in an isolated staging project.
using System;
using System.Linq;
using System.IO;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using UnityEngine.Rendering;
using Obj = UnityEngine.Object;
using MM = UnityEngine.ParticleSystem.MinMaxCurve;
public static class Temper {
 public const string Root="Assets/Game/Art/ForgeFeedback/";
 static GameObject body;
 static Dictionary<string,Material> mats=new Dictionary<string,Material>();
 static Color C(string c,float a=1){Color col;if(!ColorUtility.TryParseHtmlString("#"+c,out col)) throw new Exception(c); col.a=a; return col;}
 static Gradient Grad(string start,string end,float a,float mid=0.34f,float hold=0.36f){
  var g=new Gradient(); g.SetKeys(new[]{new GradientColorKey(C(start),0),new GradientColorKey(C(end),.89f)},
   new[]{new GradientAlphaKey(a,0),new GradientAlphaKey(a*mid,hold),new GradientAlphaKey(0,1)});return g;
 }
 static AnimationCurve Curve(params float[] pp){
  var ac=new AnimationCurve();for(int i=0;i<pp.Length;i+=2)ac.AddKey(pp[i],pp[i+1]);return ac;
 }
 static void Maps(){
  string dir=Root+"Materials";
  if(!AssetDatabase.IsValidFolder(dir))AssetDatabase.CreateFolder(Root.TrimEnd('/'),"Materials");
  foreach(var wav in Directory.GetFiles(Root+"Audio","*.wav")){
   var imp=AssetImporter.GetAtPath(wav.Replace('\\','/')) as AudioImporter;
   var settings=imp.defaultSampleSettings;settings.compressionFormat=AudioCompressionFormat.PCM;settings.loadType=AudioClipLoadType.DecompressOnLoad;settings.sampleRateSetting=AudioSampleRateSetting.PreserveSampleRate;
   imp.defaultSampleSettings=settings; imp.preloadAudioData=true; imp.SaveAndReimport();
  }
  foreach(var file in Directory.GetFiles(Root+"Maps","*.png")){
   var path=file.Replace('\\','/');string name=Path.GetFileNameWithoutExtension(file).Substring(5);
   var imp=AssetImporter.GetAtPath(path) as TextureImporter;
   imp.textureType=TextureImporterType.Default;imp.npotScale=TextureImporterNPOTScale.None;
   imp.wrapMode=TextureWrapMode.Clamp;imp.filterMode=FilterMode.Bilinear;imp.isReadable=false;
   imp.mipmapEnabled=false;imp.sRGBTexture=true;imp.alphaIsTransparency=true;imp.textureCompression=TextureImporterCompression.Uncompressed;
   imp.SaveAndReimport();
   var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(path);
   bool alpha=name=="CinderDust"||name=="Scale";
   var shader=Shader.Find("Legacy Shaders/Particles/"+(alpha?"Alpha Blended":"Additive"));
   if(!shader||!shader.isSupported)throw new Exception("unsupported "+name);
   string asset=dir+"/M_Forge"+name+".mat";
   var mat=AssetDatabase.LoadAssetAtPath<Material>(asset);
   if(!mat){mat=new Material(shader);AssetDatabase.CreateAsset(mat,asset);}
   mat.shader=shader;mat.mainTexture=tex;
   mat.SetColor("_TintColor",new Color(.5f,.5f,.5f,.5f));
   mat.SetFloat("_InvFade",name=="CinderDust"?4f:name=="Draft"||name=="Edge"?5f:14f);
   EditorUtility.SetDirty(mat);mats[name]=mat;
  }
 }
 static GameObject Node(string name){
  var o=new GameObject(name);o.transform.SetParent(body.transform,false);return o;
 }
 static void Render(Renderer r,string map){
  r.shadowCastingMode=ShadowCastingMode.Off;r.receiveShadows=false;
  r.lightProbeUsage=LightProbeUsage.Off;r.reflectionProbeUsage=ReflectionProbeUsage.Off;
  r.sharedMaterial=mats[map];r.motionVectorGenerationMode=MotionVectorGenerationMode.ForceNoMotion;
 }
 static void Open(string n,bool one=true){
  body=new GameObject("Fx"+n);
  if(one){
   var s=body.AddComponent<AudioSource>();s.playOnAwake=true;s.loop=false;s.spatialBlend=.27f;s.minDistance=5.6f;s.maxDistance=21;s.dopplerLevel=0;
   s.rolloffMode=AudioRolloffMode.Linear;s.reverbZoneMix=0;s.volume=1;s.priority=n=="Parry"||n=="Break"?40:80;
   s.clip=AssetDatabase.LoadAssetAtPath<AudioClip>(Root+"Audio/Sfx"+n+".wav");
   if(!s.clip)throw new Exception("clip "+n);
  }
 }
 static void Save(){
  var g=PrefabUtility.SaveAsPrefabAsset(body,Root+body.name+".prefab");if(!g)throw new Exception("Prefab");
  Obj.DestroyImmediate(body);
 }
 static ParticleSystem P(string n,string map,int count,float life,float size,float alpha,string c0,string c1,bool loop=false){
  var p=Node(n).AddComponent<ParticleSystem>();p.Stop(false,ParticleSystemStopBehavior.StopEmittingAndClear);
  p.useAutoRandomSeed=true;
  var m=p.main;m.loop=loop;m.duration=loop?.86f:Mathf.Max(.08f,life);m.startLifetime=life;m.startSpeed=0;m.startSize=size;m.playOnAwake=true;m.prewarm=loop;
  m.startColor=Color.white;m.maxParticles=loop?(map=="Draft"?40:12):count;m.scalingMode=ParticleSystemScalingMode.Hierarchy;m.simulationSpace=loop?ParticleSystemSimulationSpace.Local:ParticleSystemSimulationSpace.World;
  m.cullingMode=ParticleSystemCullingMode.AlwaysSimulate;m.gravityModifier=0;
  var em=p.emission;em.enabled=true;em.rateOverTime=0;
  if(loop)em.rateOverTime=count;else em.SetBursts(new[]{new ParticleSystem.Burst(0,(short)count)});
  var sh=p.shape;sh.enabled=false;
  var col=p.colorOverLifetime;col.enabled=true;col.color=Grad(c0,c1,alpha,.8f,.38f);
  var r=p.GetComponent<ParticleSystemRenderer>();r.renderMode=ParticleSystemRenderMode.Billboard;r.alignment=ParticleSystemRenderSpace.View;r.maxParticleSize=.58f;r.minParticleSize=0;
  Render(r,map);return p;
 }
 static void Size(ParticleSystem p,params float[] xy){var s=p.sizeOverLifetime;s.enabled=true;s.size=new MM(1,Curve(xy));}
 static ParticleSystem Stamp(string n,string map,float life,float width,float a,string c0,string c1,float angle=0,bool expand=false){
  var p=P(n,map,1,life,width,a,c0,c1);
  var m=p.main;m.startRotation=-angle*Mathf.Deg2Rad;
  float dz=body.name=="FxBreak"?.16f:body.name=="FxFinish"?.071f:body.name=="FxBlock"?.137f:body.name=="FxCut"?.128f:.072f;
  p.GetComponent<ParticleSystemRenderer>().pivot=Vector3.forward*dz;
  if(expand)Size(p,0,.36f,.31f,.78f,1,1.08f);else Size(p,0,.78f,.18f,1,.58f,.82f,1,.1f);
  return p;
 }
 static ParticleSystem Spray(string n,string map,int count,float life,float size,float speed,float gravity,float a,string c0,string c1,float arc=180,float tilt=0,float stretch=0){
  var p=P(n,map,count,life,size,a,c0,c1);
  if(arc<180)p.transform.localRotation=Quaternion.Euler(-90,0,tilt);
  var m=p.main;m.startSpeed=new MM(speed*.42f,speed);m.startLifetime=new MM(life*.62f,life);m.startSize=new MM(size*.48f,size);m.gravityModifier=gravity;
  var sh=p.shape;sh.enabled=true;sh.shapeType=arc>=180?ParticleSystemShapeType.Sphere:ParticleSystemShapeType.Cone;
  sh.angle=Mathf.Min(arc,88);sh.radius=.014f;sh.radiusThickness=1;
  if(stretch>0){
   var r=p.GetComponent<ParticleSystemRenderer>();r.renderMode=ParticleSystemRenderMode.Stretch;r.velocityScale=stretch;r.lengthScale=1.62f;
  }else{
   m.startRotation=new MM(0,6.28f);
   var rot=p.rotationOverLifetime;rot.enabled=true;rot.z=new MM(-9,9);
  }
  Size(p,0,.87f,.14f,1,.65f,.75f,1,.18f);return p;
 }
 static void Plume(string n,int count,float life,float size,float speed,float a){
  var p=Spray(n,"CinderDust",count,life,size,speed,.03f,a,"C6A080","654844",75);
  Size(p,0,.24f,.37f,.68f,1,1);
 }
 static void Body(){
  Open("Cut");
  Stamp("Nick","Gash",.098f,.58f,.95f,"FFD9A9","E04521",-7);
  Stamp("Hot spot","Feather",.113f,.42f,.67f,"FF7932","CE2C12");
  Spray("Hot scale","Scale",8,.219f,.069f,2.38f,1.21f,.95f,"E46541","541919");
  Spray("Shear","Sliver",6,.116f,.026f,3.09f,.46f,.93f,"FFB076","BC281B",45,-53,.028f);
  Save();
  Open("Block");
  Stamp("Catch","Anvil",.081f,.414f,.91f,"EBFBFF","7395B7",19);
  Stamp("Cold heart","Feather",.115f,.47f,.51f,"99BBEA","21516E");
  Spray("Skid","Sliver",10,.154f,.027f,3.47f,1.05f,.93f,"FFE1A5","F56723",54,57,.027f);
  Spray("Filings","Feather",7,.19f,.058f,1.82f,1.78f,.82f,"FFA346","B5390A");
  Save();
  Open("Parry");
  Stamp("White steel","Anvil",.087f,.978f,1,"FFF9CC","FFA130",5);
  Stamp("Quench","Quench",.133f,.967f,.94f,"FFF4BA","FE8E35",0,true);
  Stamp("Incandescence","Feather",.097f,.613f,.68f,"FFBB58","F74A07");
  Spray("Splay","Sliver",18,.164f,.028f,5.76f,1.35f,1,"FFF5C4","FF8420",180,0,.024f);
  Spray("Clinkers","Feather",13,.202f,.068f,3.81f,2,.97f,"FFCA55","FF4803");
  Save();
  Open("Break");
  Stamp("Broken circle","Rift",.241f,1.41f,1,"FFBC78","F33816",-8,true);
  Stamp("Rend","Gash",.132f,.87f,.78f,"FFBB62","F8461C",39);
  Stamp("Spall light","Feather",.218f,.85f,.58f,"FA601B","C22009");
  Spray("Black scale","Scale",17,.474f,.122f,2.95f,2,.94f,"FF9056","48292D");
  Spray("Copper","Sliver",15,.331f,.039f,4.44f,2,1,"FFA13E","E8340F",180,0,.04f);
  Spray("Droplets","Feather",19,.405f,.089f,3.31f,2.1f,.98f,"FFA336","D22509");
  Save();
  Open("Finish");
  Stamp("Keel","Gash",.213f,1.57f,.92f,"FFFFED","F56C20",8);
  Stamp("Last glint","Anvil",.148f,1.22f,.92f,"FFF1C2","FA7635",29);
  Stamp("Afterglow","Feather",.316f,1.13f,.77f,"FFC162","EF4420");
  Spray("Follow through","Sliver",21,.293f,.034f,5.65f,1.13f,1,"FFF3A4","EE6F23",38,-51,.043f);
  Spray("Oxide","Scale",16,.48f,.113f,2.65f,1.67f,.97f,"FB793D","5D2831");
  Spray("Last coals","Feather",21,.61f,.074f,2.36f,.98f,.98f,"FFB738","A62008");
  Save();
 }
 static void Hearth(){
  Open("Ignite");
  Stamp("Flint","Anvil",.093f,.586f,.88f,"FFF583","FF8820",-30);
  Stamp("Bloom","Feather",.189f,.716f,.7f,"FF9919","F44300");
  Spray("Scatter","Sliver",14,.235f,.023f,2.39f,.21f,.93f,"FFE38C","F64403",180,0,.02f);
  Spray("Tongues","Feather",15,.271f,.095f,1.84f,.34f,.94f,"FF9D22","DE2301",54);
  Save();
  Open("FireHit");
  Stamp("Flare","Feather",.135f,.46f,.56f,"FF8403","FD3100");
  Spray("Blisters","Feather",12,.235f,.117f,2.05f,.28f,.89f,"FF871A","E22A01");
  Spray("Jet","Sliver",9,.207f,.028f,3.44f,.44f,.91f,"FFA92A","FD3A00",49,-18,.019f);
  Save();
  Open("CrushGround");
  Stamp("Scrape","Anvil",.114f,.87f,.85f,"FFD592","F44712",-14).transform.localPosition=Vector3.up*.049f;
  Plume("Stone powder",10,.408f,.38f,1.28f,.43f);
  Spray("Debris","Scale",14,.395f,.079f,3.16f,1.36f,.88f,"BE9166","685A63",66);
  Spray("Edge sparks","Sliver",19,.309f,.034f,4.73f,1.42f,1,"FFCA65","FF4A15",68,0,.03f);
  Save();
  Open("Step");
  Plume("Grit",9,.246f,.345f,1.37f,.29f);
  Spray("Sand","Scale",7,.192f,.052f,1.98f,1.16f,.77f,"BAAB98","72605B",63);
  Save();
 }

 static void Blade(){
  Open("BladeFire",false);
  var l=Node("Ember line").AddComponent<LineRenderer>();Render(l,"Edge");l.useWorldSpace=false;l.alignment=LineAlignment.View;l.textureMode=LineTextureMode.Stretch;l.positionCount=5;
  l.SetPositions(new[]{Vector3.forward*.018f,Vector3.forward*.18f,Vector3.forward*.54f,Vector3.forward*.866f,Vector3.forward*.999f});
  l.widthMultiplier=.234f;l.widthCurve=Curve(0,.41f,.16f,.88f,.63f,1,.86f,.77f,1,.09f);
  l.startColor=new Color(1,.8f,.71f,.88f); l.endColor=new Color(1,1,1,.97f);
  var p=P("Licks","Draft",121,.208f,.163f,.88f,"FFF4D0","FF9348",true);
  var m=p.main;m.startLifetime=new MM(.143f,.227f);m.startSize=new MM(.135f,.247f);m.startRotation=new MM(-.59f,.59f);
  var sh=p.shape;sh.enabled=true;sh.shapeType=ParticleSystemShapeType.Box;sh.position=new Vector3(0,.002f,.52f);sh.scale=new Vector3(.038f,.027f,.90f);
  var v=p.velocityOverLifetime;v.enabled=true;v.space=ParticleSystemSimulationSpace.World;v.y=.19f;
  var uv=p.textureSheetAnimation;uv.enabled=true;uv.mode=ParticleSystemAnimationMode.Grid;uv.numTilesX=4;uv.numTilesY=4;uv.cycleCount=1;uv.frameOverTime=new MM(1,AnimationCurve.Linear(0,0,1,1));uv.startFrame=new MM(0,.999f);
  var pr=p.GetComponent<ParticleSystemRenderer>();pr.pivot=new Vector3(0,.239f,0);
  Size(p,0,.43f,.28f,1,.6f,.86f,1,.28f);
  var c=p.colorOverLifetime;c.color=Grad("FFE8C4","FF6610",.9f,.77f,.62f);
  p=P("Lifted sparks","Feather",21,.248f,.034f,1,"FFCD69","FF4A0D",true);
  m=p.main;m.simulationSpace=ParticleSystemSimulationSpace.World;m.prewarm=false;m.startSize=new MM(.021f,.061f);m.startLifetime=new MM(.123f,.294f);
  sh=p.shape;sh.enabled=true;sh.shapeType=ParticleSystemShapeType.Box;sh.position=new Vector3(0,0,.54f);sh.scale=new Vector3(.066f,.035f,.8f);
  v=p.velocityOverLifetime;v.enabled=true;v.space=ParticleSystemSimulationSpace.World;v.x=new MM(-.28f,.28f);v.y=new MM(.36f,1.05f);v.z=new MM(-.31f,.31f);
  Save();
  Open("Swing",false);
  foreach(var t in new[]{.18f,.52f,.79f,.97f}){
   var trail=Node("Wake "+(int)(100*t)).AddComponent<TrailRenderer>();trail.transform.localPosition=Vector3.forward*t;
   Render(trail,"Skim");trail.autodestruct=false;trail.emitting=true;trail.alignment=LineAlignment.View;trail.textureMode=LineTextureMode.Stretch;
   trail.time=.04f+.041f*t;trail.minVertexDistance=.021f;trail.numCornerVertices=1;trail.numCapVertices=1;
   trail.widthMultiplier=t>.93f?.055f:.108f+.037f*t;
   trail.widthCurve=Curve(0,.84f,.23f,1,1,.02f);trail.colorGradient=Grad("C0DFEF","7186AA",t>.93f?.79f:.176f+t*.212f,.47f,.34f);
  }
  Save();
 }
 public static void Export(){
  if(!File.Exists("../owner.txt"))throw new Exception("Staging only");
  Maps();Body();Hearth();Blade();AssetDatabase.SaveAssets();AssetDatabase.Refresh();
  Debug.Log("FORGE export ok");
 }
}
