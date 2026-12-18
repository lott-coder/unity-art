using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
class LensBench{
 static string src=Environment.GetEnvironmentVariable("PARISH_SRC")+"/";
 static string parentHome="Assets/Procession/Art/Environment/";
 static string home=parentHome+"GraveRiver/";
 static string res="Assets/Procession/Resources/Procession/Environment/";
 static string prefix="Knight";
 static Vector3 V(float[] a)=>new Vector3(a[0],a[1],a[2]);
 static Vector3 P(float x,float y,float z)=>new Vector3(x,y,z);
 static GameObject city;
 static Transform T(string path)=>city.transform.Find(path);
 static Camera cam;
 static void Shot(string name,Vector3 eye,Vector3 target,float fov=59){
  cam.transform.position=eye;cam.transform.LookAt(target);cam.fieldOfView=fov;
  var rt=cam.targetTexture;cam.Render();RenderTexture.active=rt;
  var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
  tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();
  File.WriteAllBytes(src+"Review/"+prefix+"_"+name+".jpg",tex.EncodeToJPG(95));Object.DestroyImmediate(tex);RenderTexture.active=null;
 }
 static void CheckWalk(){
   float[][] pieces={new float[]{-3.5f,3.5f,62f,76f,8f,0f,0f},
new float[]{-17f,17f,76f,84f,8f,0f,0f},
new float[]{-4f,4f,84f,94f,8f,-2.75f,0f},
new float[]{-4f,4f,94f,106f,5.25f,0f,0f},
new float[]{4f,12f,96f,104f,5.25f,0f,2.75f},
new float[]{17f,28f,76f,84f,8f,0f,0f},
new float[]{22f,28f,84f,96f,8f,0f,0f},
new float[]{12f,28f,96f,110f,8f,0f,0f},
new float[]{-16f,-10f,84f,100f,8f,-4f,0f},
new float[]{-16f,-10f,100f,111f,4f,0f,0f},
new float[]{-4f,4f,106f,111f,5.25f,-1.25f,0f},
new float[]{-16f,4f,111f,117f,4f,0f,0f},
new float[]{-4f,4f,117f,126f,4f,3f,0f},
new float[]{-12f,12f,126f,150f,7f,0f,0f}};int count=0;float err=0f;
   Physics.SyncTransforms();
   foreach(var s in pieces){
    for(int i=0;i<4;i++)for(int j=0;j<7;j++){
     float u=(i+.5f)/4,v=(j+.5f)/7;
     float x=Mathf.Lerp(s[0],s[1],u),z=Mathf.Lerp(s[2],s[3],v),y=s[4]+s[5]*v+s[6]*u;
     if(!Physics.Raycast(P(x,y+.3f,z),Vector3.down,out RaycastHit hit,.66f))throw new Exception("gap near "+P(x,y,z));
     err=Mathf.Max(err,Mathf.Abs(hit.point.y-y));count++;
    }
   }
   if(err>.004f)throw new Exception("incline "+err);
   if(Physics.SphereCast(P(0,9.5f,60),.9f,Vector3.forward,out RaycastHit obstacle,19))throw new Exception("portal blocked by "+obstacle.transform.name);
   Debug.Log("Ground "+pieces.Length+" sections, "+count+" probes, max delta "+err+" m, return portal clear");
 }
 static void Capture(){
  QualitySettings.shadowDistance=80;QualitySettings.shadows=ShadowQuality.All;QualitySettings.pixelLightCount=5;
  RenderSettings.skybox=AssetDatabase.LoadAssetAtPath<Material>(res+"Eclipse.mat");
  RenderSettings.ambientMode=AmbientMode.Trilight;RenderSettings.ambientSkyColor=new Color(.42f,.5f,.64f);RenderSettings.ambientEquatorColor=new Color(.32f,.35f,.42f);RenderSettings.ambientGroundColor=new Color(.21f,.19f,.21f);
  RenderSettings.fog=true;RenderSettings.fogMode=FogMode.ExponentialSquared;RenderSettings.fogDensity=.0102f;RenderSettings.fogColor=new Color(.43f,.487f,.566f);
  cam=new GameObject("Study").AddComponent<Camera>();cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.clearFlags=CameraClearFlags.Skybox;
  cam.targetTexture=new RenderTexture(1600,900,24,RenderTextureFormat.ARGB32){antiAliasing=2};
  var parish=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(res+"HangingParish.prefab"));
  AssetDatabase.LoadAssetAtPath<AnimationClip>(res+"Genuflection.anim").SampleAnimation(parish,1);
  parish.transform.Find("RoyalGate").GetComponent<MeshRenderer>().enabled=false;
  parish.transform.Find("Approach").gameObject.SetActive(true);
  parish.transform.Find("Shortcut").localEulerAngles=P(-38.6598f,0,0);
  var rider=Object.Instantiate(Resources.Load<GameObject>("Characters/Knight"));
  var a=rider.GetComponent<Animation>();
  var pose=a.GetClip("Idle");
  if(pose==null)throw new Exception("missing Idle");
  pose.SampleAnimation(rider,0);
  T("GateL").localEulerAngles=P(0,-90,0);T("GateR").localEulerAngles=P(0,90,0);
  CheckWalk();
  void Study(int n,Vector3 basePt,float yaw=0,float pitch=12,bool looking=false){
   pose.SampleAnimation(rider,.09f);
   rider.transform.SetPositionAndRotation(basePt,Quaternion.Euler(0,yaw,0));
   Physics.SyncTransforms();
   Vector3 pivot=basePt+Vector3.up*1.48f,dir=Quaternion.Euler(pitch,yaw,0)*Vector3.forward;
   float d=4.35f;
   if(Physics.SphereCast(pivot,.235f,-dir,out RaycastHit hit,d,~0,QueryTriggerInteraction.Ignore))d=Mathf.Max(.36f,hit.distance-.09f);
   Debug.Log("Lens "+n+" "+basePt+" boom "+d+" at "+(pivot-dir*d));
   if(looking)Shot(n.ToString("00"),P(0,9.42f,140),P(0,11.29f,154));
   else Shot(n.ToString("00"),pivot-dir*d,pivot+dir*1.4f);
  }
  Study(0,P(0,8,59));Study(1,P(0,8,68),180);Study(2,P(0,8,81));Study(3,P(0,8,83.2f),12,17);
  Study(4,P(25,8,89));Study(5,P(-1.1f,5.25f,98.6f),71);Study(6,P(-1,5.25f,99),0,17);
  T("Tide").localPosition=T("Wake").localPosition=P(0,5.61f,0);T("Wake").gameObject.SetActive(true);T("Herald").localEulerAngles=P(0,0,19);
  Study(7,P(-1,5.25f,99),0,17);Study(8,P(-1.1f,5.25f,98.6f),71);Study(9,P(14.25f,8,100.11f),56);
  Study(10,P(19,8,108.5f));T("Sluice").localPosition=P(0,4.8f,0);T("Tide").localPosition=P(0,3.24f,0);
  T("Herald").localEulerAngles=Vector3.zero;T("Wake").gameObject.SetActive(false);
  Study(11,P(19,8,108.5f));Study(12,P(-13,5.5f,94),0,19);Study(13,P(-12.92f,4,114),89);
  Study(14,P(0,4,115),0,-5);Study(15,P(0,7,131));Study(16,P(-7.45f,7,138),90);
  Study(17,P(0,7,147.92f));T("Ordinary").gameObject.SetActive(false);T("City").gameObject.SetActive(true);
  Study(18,P(0,7,147.92f),0,12,true);
  T("City").gameObject.SetActive(false);T("Ark").gameObject.SetActive(false);T("Sea").gameObject.SetActive(true);
  Study(19,P(0,7,147.92f),0,12,true);
  Study(20,P(0,7,148),0,12);
  Study(21,P(2.92f,8,67),-90,12);
  Study(22,P(-3.15f,8,69),90,12);
  Study(23,P(20,8,108),210,12);
  Study(24,P(3.86f,5.25f,104),34,12);
 }
 public static void Validate(){
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
  city=Object.Instantiate(Resources.Load<GameObject>("Procession/Environment/GraveRiver"));
  var r=city.GetComponentsInChildren<MeshRenderer>(true);
  if(r.Length!=28||r.Any(x=>!x.GetComponent<MeshFilter>().sharedMesh||x.sharedMaterials.Any(m=>!m||!m.shader||!m.shader.isSupported)))throw new Exception("resource import");
  Capture();
  Debug.Log("Read back 28 renderers, materials and hero; 25 poses");
 }
}
