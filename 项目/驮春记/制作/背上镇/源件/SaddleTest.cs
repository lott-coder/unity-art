using UnityEngine;
using UnityEngine.TestTools;
using NUnit.Framework;
using System.Collections;
using System.IO;
using System;
using System.Linq;
public class SpringTownTest {
 [UnityTest] public IEnumerator LoadTravelStayAndReturn() {
  var prefab=Resources.Load<GameObject>("SpringTown/ManmanTown");
  Assert.NotNull(prefab);
  var g=UnityEngine.Object.Instantiate(prefab);
  var tr=g.transform;var motion=g.GetComponent<Animation>();
  var body=tr.Find("Caravan/Lift");var town=body.Find("Town");var lid=body.Find("Head/OrbR/Lids").GetComponent<SkinnedMeshRenderer>();
  var outDir=Environment.GetEnvironmentVariable("MM_PLAY");
  var view=new GameObject("ProofCamera").AddComponent<Camera>();
  var sun=new GameObject("ProofLight").AddComponent<Light>();
  try {
   foreach(var mf in g.GetComponentsInChildren<MeshFilter>(true))Assert.IsTrue(mf.sharedMesh&&mf.sharedMesh.vertexCount>0,mf.name);
   foreach(var r in g.GetComponentsInChildren<Renderer>(true))Assert.IsTrue(r.sharedMaterial&&r.sharedMaterial.mainTexture&&r.sharedMaterial.shader.isSupported,r.name);
   Assert.AreEqual(4,motion.GetClipCount());
   Assert.AreEqual(7,g.GetComponentsInChildren<SkinnedMeshRenderer>(true).Length);
   yield return null;yield return null;
   Assert.IsTrue(motion.IsPlaying("Slumber"));Assert.AreEqual(0,body.position.y,.001);
   view.clearFlags=CameraClearFlags.SolidColor;view.backgroundColor=new Color(.76f,.87f,1);
   RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Trilight;
   RenderSettings.ambientSkyColor=new Color(.77f,.82f,.89f);RenderSettings.ambientEquatorColor=new Color(.66f,.69f,.76f);RenderSettings.ambientGroundColor=new Color(.44f,.39f,.49f);
   sun.type=LightType.Directional;sun.transform.eulerAngles=new Vector3(41,146,0);sun.shadows=LightShadows.Soft;sun.intensity=1.28f;sun.color=new Color(1,.92f,.79f);
   Action<string,Vector3,Vector3,float> capture=(id,p,target,fov)=>{
    view.transform.position=p;view.transform.LookAt(target);view.fieldOfView=fov;view.aspect=16f/9;
    var rt=RenderTexture.GetTemporary(1280,720,24);var tx=new Texture2D(1280,720,TextureFormat.RGB24,false);
    view.targetTexture=rt;view.Render();RenderTexture.active=rt;tx.ReadPixels(new Rect(0,0,1280,720),0,0);tx.Apply();File.WriteAllBytes(Path.Combine(outDir,id+".png"),tx.EncodeToPNG());
    view.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);UnityEngine.Object.Destroy(tx);
   };
   capture("PlayHome",new Vector3(0,3.4f,-12.3f),new Vector3(0,1.45f,-3),53);
   string[][] steps={new[]{"Apricot/Blossom1","Tea/Embers"},new[]{"Apricot/Blossom2","Kites/Soar0","Kites/Soar1"},new[]{"Apricot/Blossom3","Stars/Asterism"}};
   for(int i=0;i<3;i++){
    foreach(string path in steps[i]){var a=town.Find(path).gameObject;Assert.IsFalse(a.activeSelf);a.SetActive(true);}
    town.Find("Apricot/Hoar"+(i+1)).gameObject.SetActive(false);yield return null;
    for(int k=0;k<=i;k++)foreach(var path in steps[k])Assert.IsTrue(town.Find(path).gameObject.activeInHierarchy);
   }
   capture("PlaySpring",new Vector3(2,4.6f,-10),new Vector3(0,3,.2f),56);
   foreach(var n in new[]{"EndingTravel","EndingStay"}){
    motion.Play(n);motion[n].speed=0;motion[n].time=2.82f;motion.Sample();yield return null;
    Assert.Greater(lid.GetBlendShapeWeight(0),99);capture("PlayEye",new Vector3(12,-4.65f,32),new Vector3(5,-7,23),35);
    motion[n].time=17.97f;motion.Sample();yield return null;
    Assert.AreEqual(5.6f,body.position.y,.01f);Assert.AreEqual(n=="EndingTravel"?12:0,body.position.z,.01f);
    capture("Play"+n,new Vector3(45,8,52),new Vector3(0,-1,11),42);
    motion.Play("SpringIdle");yield return null;yield return null;Assert.AreEqual(0,body.position.magnitude,.001f);
    Assert.AreEqual(0,tr.Find("Horizon").position.y+5.6,.002);
   }
   Physics.SyncTransforms();
   foreach(Transform mark in town.Find("Marks")){
     if(mark.name=="SpringSeed")continue;
     var p=mark.position;Assert.IsTrue(Physics.Raycast(p+Vector3.up*.4f,Vector3.down,.47f),mark.name);
     Assert.IsFalse(Physics.CheckCapsule(p+Vector3.up*.4f,p+Vector3.up*1.45f,.34f),mark.name);
   }
   Debug.Log("SpringTown PlayMode OK. "+g.GetComponentsInChildren<Renderer>(true).Length+" renderers, "+g.GetComponentsInChildren<BoxCollider>().Length+" box colliders");
  } finally {UnityEngine.Object.Destroy(g);UnityEngine.Object.Destroy(view.gameObject);UnityEngine.Object.Destroy(sun.gameObject);}
 }
}
