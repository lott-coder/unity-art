using UnityEngine;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine.Rendering;
using Obj=UnityEngine.Object;
using static UnityEngine.Mathf;
public static partial class Sample{
 static Camera cam;static RenderTexture rt;static Texture2D pixels;static List<(GameObject g,AnimationClip c,float t)> acts=new List<(GameObject g,AnimationClip c,float t)>();
 static List<GameObject> all=new List<GameObject>();
 static Vector3 X=Vector3.right,Y=Vector3.up,Z=Vector3.forward,O=Vector3.zero,U=Vector3.one;
 static Vector3 V(float x,float y,float z)=>new Vector3(x,y,z);
 static void LightBox(){
  UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);
  RenderSettings.ambientMode=AmbientMode.Trilight;RenderSettings.ambientSkyColor=new Color(.68f,.76f,.88f);
  RenderSettings.ambientEquatorColor=new Color(.54f,.58f,.68f);RenderSettings.ambientGroundColor=new Color(.39f,.34f,.44f);
  var l=new GameObject("Sun").AddComponent<Light>();l.type=LightType.Directional;l.color=new Color(1,.92f,.8f);l.intensity=1.19f;l.transform.rotation=Quaternion.Euler(42,-38,0);l.shadows=LightShadows.Soft;l.shadowStrength=.63f;
  cam=new GameObject("Camera").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.145f,.212f,.247f);cam.nearClipPlane=.02f;cam.farClipPlane=250;
 }
 static void Size(int w,int h){
  if(rt){cam.targetTexture=null;rt.Release();Obj.DestroyImmediate(rt);Obj.DestroyImmediate(pixels);}
  rt=new RenderTexture(w,h,24,RenderTextureFormat.ARGB32);rt.antiAliasing=4;cam.targetTexture=rt;cam.aspect=(float)w/h;pixels=new Texture2D(w,h,TextureFormat.RGB24,false);
 }
 static void View(Vector3 pos,Vector3 look,float fov=54){cam.orthographic=false;cam.fieldOfView=fov;cam.transform.SetPositionAndRotation(pos,Quaternion.LookRotation(look-pos));}
 static void Snap(string file,bool jpg=false){
  cam.Render();RenderTexture.active=rt;pixels.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);pixels.Apply();RenderTexture.active=null;
  File.WriteAllBytes("frames/"+file+(jpg?".jpg":".png"),jpg?pixels.EncodeToJPG(93):pixels.EncodeToPNG());
 }
 static void Clear(){foreach(var g in all)if(g)Obj.DestroyImmediate(g);all.Clear();acts.Clear();}
 static GameObject Get(string id,Vector3 p,float yaw=0){
  var g=Obj.Instantiate(Resources.Load<GameObject>(id));all.Add(g);g.transform.SetPositionAndRotation(p,Quaternion.Euler(0,yaw,0));g.name=id;
  if(g.TryGetComponent(out Animator a))a.enabled=false;if(g.TryGetComponent(out Animation b))b.enabled=false;return g;
 }
 static GameObject Fx(string id,Vector3 p,float t=0,float yaw=0){
  var g=Get("SpringFX/"+id,p,yaw);var c=g.GetComponent<Animation>().clip;c.SampleAnimation(g,t*c.length);acts.Add((g,c,0));return g;
 }
 static GameObject Hero(Vector3 p,string id,float t=0,float yaw=0){
  var g=Get("SpringCast/Qinghe",p,yaw);
  var c=AssetDatabase.LoadAssetAtPath<AnimationClip>("Assets/SpringCast/Motions/Qinghe_"+id+".anim");c.SampleAnimation(g,c.length*t);acts.Add((g,c,0));return g;
 }
 static GameObject Enemy(Vector3 p,string id,string act="Idle",float t=.1f,float yaw=180){
  var g=Get("SpringFauna/"+id,p,yaw);var c=g.GetComponent<Animation>().GetClip(act);if(!c)throw new Exception(id+" no "+act);
  c.SampleAnimation(g,t*c.length);acts.Add((g,c,0));return g;
 }
 static void Shape(GameObject path,float r,float length){
  var a=path.transform.Find("Near");var b=path.transform.Find("Far");var s=path.transform.Find("Span");
  a.localScale=b.localScale=U*r;b.localPosition=a.localPosition+Z*length;s.localScale=V(r,1,length);
 }
 static void Arena(GameObject g,Vector3 center,float r,Vector3 safe=default,float inner=0,Vector4 wall=default){
  foreach(var x in g.GetComponentsInChildren<MeshRenderer>()){
   var b=new MaterialPropertyBlock(); x.GetPropertyBlock(b); b.SetVector("_Arena",new Vector4(center.x,center.z,r,1));if(inner>0)b.SetVector("_Safe",new Vector4(safe.x,safe.z,inner,1));b.SetVector("_Wall",wall);x.SetPropertyBlock(b);
  }
 }
 static void Floor(float f=.58f){
  var a=GameObject.CreatePrimitive(PrimitiveType.Cube);a.transform.position=-Y*.5f;a.transform.localScale=V(80,1,80);
  a.GetComponent<Renderer>().sharedMaterial=new Material(Shader.Find("Standard")){color=new Color(f*.85f,f*.99f,f*1.14f)};all.Add(a);
 }
 static void Proof(){
  Size(1120,700);
  var g=Fx("WarmField",O);
  foreach(Transform a in g.transform)a.gameObject.SetActive(a.name=="Cradle0");
  var aim=V(.30f,.351f,.07f);
  foreach(int i in new[]{0,90,180,33}){View(aim+Quaternion.Euler(0,i,0)*(-Z),aim);cam.orthographic=true;cam.orthographicSize=.387f;Snap("Twig"+i);}
  Clear();Floor();Fx("WarmField",O,.24f);View(V(1.34f,1.48f,-1.65f),Y*.49f,46);Snap("Pit");
  Clear();Floor(.72f);Sight();View(V(0,7,-6),Z*2);Snap("First");Clear();
 }
 static void Sight(){
  Hero(O,"Idle").transform.Find("SeedCarried").gameObject.SetActive(false);Fx("WarmField",Z*6);Shape(Fx("RecallGuide",Z*6,.25f,180),.85f,6);
  foreach(var p in new[]{V(.59f,0,1.97f),V(-.62f,0,3.85f),V(-2.6f,0,2)}){
    Enemy(p,"Hantuan");if(p.x>-2){Fx("PreviewMark",p+Y*1.55f,.2f);Fx("PreviewFoot",p,.28f);}
  }
  Shape(Fx("Path_Lock",X*3+Z*3,.64f,-90),.78f,5.9f);
 }
 public static void Early(){Loom.Make();LightBox();Proof();}
}
