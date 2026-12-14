using System;
using System.Text;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEditor;
using UnityEngine.Rendering;
using Object=UnityEngine.Object;
public static partial class Hearth{
 class Live {
  public GameObject g;public Animation act;public SkinnedMeshRenderer[] skins;public Mesh[] baked;public GameObject[] visible;
  public Live(string id){
   g=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(pref+id+".prefab"));act=g.GetComponent<Animation>();skins=g.GetComponentsInChildren<SkinnedMeshRenderer>(true);
   baked=new Mesh[skins.Length];visible=new GameObject[skins.Length];int j=0;
   foreach(var sm in skins){
    if(!sm.sharedMesh||!sm.sharedMaterial||!sm.sharedMaterial.mainTexture||sm.bones.Any(t=>!t))throw new Exception("Missing "+id);
    sm.enabled=false;
    var o=new GameObject("Still"+sm.name);o.transform.SetParent(g.transform,false);
    o.AddComponent<MeshFilter>().sharedMesh=baked[j]=new Mesh();o.AddComponent<MeshRenderer>().sharedMaterial=sm.sharedMaterial;visible[j++]=o;
   }
  }
  public void Pose(string name,float u){
   var c=act.GetClip(name);c.SampleAnimation(g,c.length*u);
   for(int j=0;j<skins.Length;j++){
    visible[j].SetActive(skins[j].gameObject.activeSelf);if(!visible[j].activeSelf)continue;
    skins[j].BakeMesh(baked[j]);baked[j].bounds=new Bounds(Vector3.zero,Vector3.one*12);
   }
  }
  public void End(){foreach(var m in baked)Object.DestroyImmediate(m);Object.DestroyImmediate(g);}
 }
 static Camera cam;static RenderTexture rt;static Texture2D tex;
 static void Scene(int width,int height){
  rt=RenderTexture.GetTemporary(width,height,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);tex=new Texture2D(width,height,TextureFormat.RGB24,false);
  if(cam==null){
   foreach(var o in Object.FindObjectsOfType<Light>())o.enabled=false;
   cam=new GameObject("Study").AddComponent<Camera>();cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.84f,.827f,.77f);cam.nearClipPlane=.075f;
   RenderSettings.ambientMode=AmbientMode.Flat;RenderSettings.ambientLight=new Color(.67f,.65f,.71f);
   var a=new GameObject("Key").AddComponent<Light>();a.type=LightType.Directional;a.intensity=1.05f;a.color=new Color(1,.951f,.87f);a.transform.rotation=Quaternion.Euler(38,151,0);
   var b=new GameObject("Rim").AddComponent<Light>();b.type=LightType.Directional;b.intensity=.9f;b.color=new Color(.61f,.796f,1);b.transform.rotation=Quaternion.Euler(37,-49,0);
  }
  cam.targetTexture=rt;cam.aspect=(float)width/height;
 }
 static void Aim(int i,float yaw,float pitch,bool game=false){
  float[] heights={.515f,.812f,.515f,.912f,1.07f,1.61f};float[] distances={2.03f,2.75f,2.72f,4.65f,6.74f,5.97f};
  var focus=new Vector3(0,heights[i],i==4?-.44f:0);
  cam.fieldOfView=game?54:42;
  if(game){focus=new Vector3(0,.96f,1.95f);yaw=0;pitch=33.48f;}
  var dir=Quaternion.Euler(pitch,180+yaw,0);cam.transform.SetPositionAndRotation(focus-dir*Vector3.forward*(game?7.9f:distances[i]),dir);
 }
 static void Snap(string path){
  cam.Render();RenderTexture.active=rt;tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply();RenderTexture.active=null;File.WriteAllBytes(path+".jpg",tex.EncodeToJPG(95));
 }
 public static void Check(){
  Scene(750,615);Directory.CreateDirectory("proof");var log=new StringBuilder("id,clip,frames,low,frame,part,high,loopGap,visibleFirst\n");
  for(int i=0;i<ids.Length;i++){
   var id=ids[i];var l=new Live(id);var verts=new List<Vector3>();var start=new List<Vector3>();
   Aim(i,34,i==4?36:18);l.Pose("Idle",0);Snap("proof/"+id);
   bool[] defaults=l.skins.Select(s=>s.gameObject.activeSelf).ToArray();
   Debug.Log("BUDGET "+id+" "+l.skins.Sum(s=>s.sharedMesh.triangles.Length/3)+" "+l.act.GetClipCount()+" "+l.skins.Length+" "+l.skins[0].bones.Length);
   foreach(AnimationState state in l.act){
    for(int j=0;j<defaults.Length;j++)l.skins[j].gameObject.SetActive(defaults[j]);
    var c=state.clip;var n=Mathf.RoundToInt(c.length*30);float low=20,hi=-20,err=0;int frame=-1;string group="",shown="";
    for(int k=0;k<=n;k++){
     l.Pose(c.name,k/(float)n);
     for(int j=0;j<l.baked.Length;j++){
      if(!l.visible[j].activeSelf)continue;
      if(k==0)shown+=l.skins[j].name+" ";
      l.baked[j].GetVertices(verts);
      if(j==0 && k==0){start.Clear();start.AddRange(verts);}
      for(int t=0;t<verts.Count;t++){
       var v=verts[t];if(v.y<low){low=v.y;group=l.skins[j].name;frame=k;}
       if(v.y>hi)hi=v.y;
       if(k==n&&j==0&&c.wrapMode==WrapMode.Loop)err=Mathf.Max(err,(v-start[t]).magnitude);
      }
     }
     if(k==n && (c.name=="Break"||c.name=="Free"||c.name=="Crack"||c.name.EndsWith("_Track")||c.name=="Wake"))Snap("proof/"+id+"_"+c.name);
    }
    log.AppendLine($"{id},{c.name},{n},{low:F5},{frame},{group},{hi:F4},{err:F6},{shown}");
   }
   l.End();
  }
  File.WriteAllText("mesh.csv",log.ToString());Debug.Log("ALL CHECKED");
 }
}

