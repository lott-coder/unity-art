using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Obj=UnityEngine.Object;
public static class TSCheck {
 [Serializable] public class Part { public string name; public int start,end; public bool loop; }
 [Serializable] public class Actor { public string actor;public Part[] clips; }
 [Serializable] public class Sheet {public Actor[] actors;}
 const string D="Assets/SpringCast/",P="Assets/Resources/SpringCast/",W=@"D:\DevelopTools\Unity资深美术\项目\驮春记\制作\人物与信物\";
 static Scene sc; static Camera cam; static RenderTexture target;static Texture2D pix;static string log;
 static void Say(string s){log+=s+"\n";File.WriteAllText(W+"Audit.txt",log);}
 public static void Assemble(){
  Directory.CreateDirectory(P);Directory.CreateDirectory(D+"Motions");AssetDatabase.Refresh();
  var f=JsonUtility.FromJson<Sheet>(File.ReadAllText(W+"Acting.json"));
  string path=D+"MountainDyes.png";
  var ti=(TextureImporter)AssetImporter.GetAtPath(path);
  ti.textureCompression=TextureImporterCompression.CompressedHQ;ti.maxTextureSize=2048;ti.mipmapEnabled=true;ti.anisoLevel=4;ti.sRGBTexture=true;ti.SaveAndReimport();
  var tex=AssetDatabase.LoadAssetAtPath<Texture2D>(path);
  Say("Unity "+Application.unityVersion+" | "+Application.dataPath+" | "+SystemInfo.graphicsDeviceName+" | "+tex.format+" "+tex.width);
  string[] names={"TS_Dye","TS_Hammered","TS_Lacquer","TS_Spring"};
  foreach(string n in names){
   string fp=D+n+".mat";
   var m=AssetDatabase.LoadAssetAtPath<Material>(fp);
   if(!m){m=new Material(Shader.Find("Standard"));AssetDatabase.CreateAsset(m,fp);}
   m.mainTexture=tex;m.SetFloat("_Metallic",n==names[1]?.48f:0);m.SetFloat("_Glossiness",n==names[0]?.21f:n==names[2]?.54f:.39f);
   if(n==names[3]){m.EnableKeyword("_EMISSION");m.SetTexture("_EmissionMap",tex);m.SetColor("_EmissionColor",Color.white*.49f);}
   EditorUtility.SetDirty(m);
  }
  sc=EditorSceneManager.NewPreviewScene();var go=new GameObject("Study camera");SceneManager.MoveGameObjectToScene(go,sc);cam=go.AddComponent<Camera>();cam.scene=sc;cam.enabled=false;cam.nearClipPlane=.025f;cam.farClipPlane=35;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.17f,.24f,.29f);cam.allowHDR=false;
  target=new RenderTexture(640,640,24);target.antiAliasing=2;cam.targetTexture=target;pix=new Texture2D(640,640,TextureFormat.RGB24,false);
  foreach(int j in new int[]{0,1,2}){
   var l=new GameObject("Key");SceneManager.MoveGameObjectToScene(l,sc);var sun=l.AddComponent<Light>();sun.type=LightType.Directional;sun.intensity=new[]{1.14f,.67f,.47f}[j];l.transform.rotation=Quaternion.Euler(j==2?75:26,j==1?216:-25,0);
  }
  try{
   foreach(Actor a in f.actors)Make(a.actor,a.clips);
   foreach(string n in new[]{"ChippedBowl","SwallowKite","BrassAstrolabe"})Make(n,null);
   AssetDatabase.SaveAssets();Say("FINISHED");
  } finally{cam.targetTexture=null;RenderTexture.active=null;Obj.DestroyImmediate(pix);Obj.DestroyImmediate(target);EditorSceneManager.ClosePreviewScene(sc);}
 }
 static void Make(string n, Part[] parts){
  string src=D+n+".fbx";var imp=(ModelImporter)AssetImporter.GetAtPath(src);bool rig=parts!=null;
  imp.importLights=false;imp.importCameras=false;imp.isReadable=false;imp.importBlendShapes=false;
  imp.animationType=rig?ModelImporterAnimationType.Generic:ModelImporterAnimationType.None;
  if(rig)imp.avatarSetup=ModelImporterAvatarSetup.CreateFromThisModel;imp.importAnimation=rig;imp.animationCompression=ModelImporterAnimationCompression.Off;
  imp.materialImportMode=ModelImporterMaterialImportMode.ImportStandard;
  imp.materialLocation=ModelImporterMaterialLocation.InPrefab;
  imp.optimizeGameObjects=false;imp.importNormals=ModelImporterNormals.Import;
  if(rig){
   var def=imp.defaultClipAnimations[0];Say(n+" default "+def.name+" "+def.firstFrame+" -> "+def.lastFrame);
   imp.clipAnimations=parts.Select(p=>{
    var c=imp.defaultClipAnimations[0];c.name=p.name;c.firstFrame=def.firstFrame+p.start-1;c.lastFrame=def.firstFrame+p.end-1;c.loopTime=p.loop;c.loopPose=false;c.lockRootHeightY=true;c.lockRootRotation=true;c.lockRootPositionXZ=true;return c;
   }).ToArray();
  }
  imp.SaveAndReimport();
  var model=AssetDatabase.LoadAssetAtPath<GameObject>(src);
  var inst=Obj.Instantiate(model);inst.name=n;SceneManager.MoveGameObjectToScene(inst,sc);
  if(!rig){var root=new GameObject(n);SceneManager.MoveGameObjectToScene(root,sc);inst.name="Keepsake";inst.transform.SetParent(root.transform,false);inst=root;}
  var rs=inst.GetComponentsInChildren<Renderer>(true);
  int tris=0;
  foreach(var r in rs){
   var mats=r.sharedMaterials.Select(m=>{
     var mat=AssetDatabase.LoadAssetAtPath<Material>(D+m.name+".mat");if(!mat)throw new Exception("missing "+m.name);return mat;
   }).ToArray();
   r.sharedMaterials=mats;
   var skin=r as SkinnedMeshRenderer;
   if(skin){skin.updateWhenOffscreen=true;skin.localBounds=new Bounds(Vector3.up*.94f,new Vector3(2.6f,2.6f,3.4f));if(skin.bones.Any(b=>!b))throw new Exception("Missing bone "+skin.name);}
   Mesh me=skin?skin.sharedMesh:r.GetComponent<MeshFilter>().sharedMesh;
   for(int q=0;q<me.subMeshCount;q++)tris+=(int)me.GetIndexCount(q)/3;
  }
  Say(n+" "+tris+" tris, root rotation "+inst.transform.eulerAngles+" scale "+inst.transform.localScale+" renderers "+string.Join(", ",rs.Select(o=>o.name)));
  var clips=new List<AnimationClip>();
  if(rig){
   var anim=inst.GetComponent<Animator>();if(!anim)anim=inst.AddComponent<Animator>();anim.applyRootMotion=false;
   var ctrl=AssetDatabase.LoadAssetAtPath<AnimatorController>(D+n+".controller")??AnimatorController.CreateAnimatorControllerAtPath(D+n+".controller");
   if(ctrl.layers.Length==0)ctrl.AddLayer("Base Layer");var sm=ctrl.layers[0].stateMachine;
   var raw=AssetDatabase.LoadAllAssetsAtPath(src).OfType<AnimationClip>().ToArray();
   int ct=0;
   foreach(Part q in parts){
    var clip=Obj.Instantiate(raw.First(c=>c.name==q.name));clip.name=q.name;clip.hideFlags=HideFlags.None;
    foreach(var r in rs){
     var tag=r.name.Split('.')[0];
     if(tag=="SeedCarried"&&q.name=="ReturnSeed"){
      var seedCurve=new AnimationCurve(new Keyframe(0,1),new Keyframe(24f/30f,0));AnimationUtility.SetKeyRightTangentMode(seedCurve,0,AnimationUtility.TangentMode.Constant);
      AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(AnimationUtility.CalculateTransformPath(r.transform,inst.transform),typeof(GameObject),"m_IsActive"),seedCurve);
     }
     if(tag!="HandProp"&&tag!="Offering"&&tag!="Sprout")continue;
     r.gameObject.SetActive(false);
     var c=new AnimationCurve();
     c.AddKey(0,q.name.StartsWith("Use")&&tag=="HandProp"?1:0);
     int fi=0,fo=0;
     if(tag=="HandProp"&&q.name=="Drink"){fi=5;fo=31;}
     if(tag=="Offering"&&q.name=="ReturnSeed"){fi=24;fo=92;}
     if(tag=="Sprout"&&new[]{"Plant","DropSeed","Recall","Victory"}.Contains(q.name)){fi=(int)((q.end-q.start)*.24f);fo=(int)((q.end-q.start)*.76f);}
     if(fi>0){c.AddKey(fi/30f,1);c.AddKey(fo/30f,0);}
     for(int l=0;l<c.length;l++)AnimationUtility.SetKeyRightTangentMode(c,l,AnimationUtility.TangentMode.Constant);
     AnimationUtility.SetEditorCurve(clip,EditorCurveBinding.FloatCurve(AnimationUtility.CalculateTransformPath(r.transform,inst.transform),typeof(GameObject),"m_IsActive"),c);
    }
    var dst=D+"Motions/"+n+"_"+q.name+".anim";var existing=AssetDatabase.LoadAssetAtPath<AnimationClip>(dst);
    if(existing){EditorUtility.CopySerialized(clip,existing);Obj.DestroyImmediate(clip);clip=existing;EditorUtility.SetDirty(clip);}else AssetDatabase.CreateAsset(clip,dst);
    clip.name=q.name;EditorUtility.SetDirty(clip);clips.Add(clip);
    var state=sm.states.Select(s=>s.state).FirstOrDefault(s=>s.name==q.name)??sm.AddState(q.name,new Vector3(340+(ct%4)*235,70+(ct/4)*78,0));
    state.motion=clip;state.writeDefaultValues=false;if(ct==0)sm.defaultState=state;
    ct++;
   }
   anim.runtimeAnimatorController=ctrl;EditorUtility.SetDirty(ctrl);
   var bones=inst.GetComponentsInChildren<Transform>(true);
   Say("Animator "+(anim.avatar?anim.avatar.name:"no avatar")+" seed "+string.Join(" ",bones.Where(t=>t.name.Contains("Seed")||t.name=="Head"||t.name=="Hand.R"||t.name=="Tea").Select(t=>t.name+"="+t.position)));
  }
  var prefab=PrefabUtility.SaveAsPrefabAsset(inst,P+n+".prefab");Obj.DestroyImmediate(inst);
  if(!prefab)throw new Exception("Bad prefab");
  inst=Obj.Instantiate(prefab);SceneManager.MoveGameObjectToScene(inst,sc);
  foreach(var c in clips){
   c.SampleAnimation(inst,c.length*.5f);
   var rr=inst.GetComponentsInChildren<Renderer>(false);
   var b=new Bounds();bool set=false;
   foreach(var r in rr.OfType<SkinnedMeshRenderer>()){
    var mesh=new Mesh();r.BakeMesh(mesh);mesh.RecalculateBounds();
    foreach(Vector3 p in new[]{mesh.bounds.min,mesh.bounds.max}){var v=r.transform.TransformPoint(p);if(set)b.Encapsulate(v);else b=new Bounds(v,Vector3.zero);set=true;}
    Obj.DestroyImmediate(mesh);
   }
   Say("  "+c.name+" "+c.length.ToString("F3")+"s loop="+c.isLooping+" "+b.ToString("F3")+" active="+string.Join(",",rr.Select(r=>r.name).Where(a=>a.StartsWith("HandProp")||a=="Offering"||a=="Sprout")));
   if(c.name=="Idle"||c.name.StartsWith("Use")||new[]{"Run","Down","ReturnSeed","Drink","Plant","Brush3"}.Contains(c.name)){
    if(c.name=="ReturnSeed")c.SampleAnimation(inst,2.4f);
    Pic(n+"_"+c.name,new Vector3(0,.98f,0),157,9,2.24f);
    if(n=="Qinghe"&&c.name=="Run")Pic("back",new Vector3(0,.96f,0),0,28,2.65f);
   }
  }
  if(!rig)Pic(n,inst.GetComponentInChildren<Renderer>().bounds.center,155,23,n=="SwallowKite"?.9f:n=="ChippedBowl"?.28f:.48f);
  Obj.DestroyImmediate(inst);
 }
 static void Pic(string id,Vector3 at,float angle,float tilt,float size){
  var rot=Quaternion.Euler(tilt,angle,0);cam.transform.SetPositionAndRotation(at-rot*Vector3.forward*(size*2.25f),rot);cam.fieldOfView=25;
  cam.Render();RenderTexture.active=target;pix.ReadPixels(new Rect(0,0,640,640),0,0);pix.Apply();RenderTexture.active=null;File.WriteAllBytes(W+"Unity_"+id+".png",pix.EncodeToPNG());
 }
}


