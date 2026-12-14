using UnityEngine;
using UnityEditor;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using Obj=UnityEngine.Object;
[InitializeOnLoad]
public static class PlayProof {
 static List<Animation> instances=new List<Animation>();static int frame;static double then; static float start;
 static Animation path,mark,pit;static Camera lens;static RenderTexture rt;static String key="SpringFXProof";static Vector3 still;
 static PlayProof(){EditorApplication.update+=Step;then=EditorApplication.timeSinceStartup;}
 public static void Begin(){SessionState.SetBool(key,true);EditorApplication.EnterPlaymode();}
 static void Log(string s){File.AppendAllText("proof.txt",s+"\n");Debug.Log(s);}
 static void Step(){
  if(!SessionState.GetBool(key,false))return;
  if(EditorApplication.timeSinceStartup-then>120){SessionState.SetBool(key,false);EditorApplication.Exit(2);return;}
  if(!Application.isPlaying)return;
  try{
   if(frame==0){
    var list=Resources.LoadAll<GameObject>("SpringFX");if(list.Length!=36)throw new Exception("missing");
    foreach(var prefab in list){
     var g=Obj.Instantiate(prefab);g.name=prefab.name;
     var a=g.GetComponent<Animation>();if(!a||!a.clip||a.clip.name!=prefab.name)throw new Exception("bad binding");
     foreach(var r in g.GetComponentsInChildren<MeshRenderer>()){
       if(!r.GetComponent<MeshFilter>().sharedMesh||r.sharedMaterials.Any(m=>!m||!m.shader||!m.mainTexture||!m.shader.isSupported))throw new Exception("missing "+g.name);
     }
     instances.Add(a);g.transform.position=Vector3.right*90;
    }
    path=instances.First(a=>a.name=="Path_Lock");path.transform.position=Vector3.zero;
    pit=instances.First(a=>a.name=="WarmField");pit.transform.position=Vector3.forward*6;
    mark=instances.First(a=>a.name=="PreviewMark");mark.transform.position=Vector3.forward*3+Vector3.up*1.12f;
    lens=new GameObject("Camera").AddComponent<Camera>();lens.transform.position=new Vector3(1.2f,6,-4);lens.transform.LookAt(Vector3.forward*3);
    rt=new RenderTexture(1024,576,24);lens.targetTexture=rt;
    var lamp=new GameObject("Light").AddComponent<Light>();lamp.type=LightType.Directional;lamp.transform.rotation=Quaternion.Euler(45,35,0);
    start=Time.time;Log("Prefabs and animation references verified "+instances.Count);
   }
   if(frame==3){
    Log("Active native clips "+instances.Count(a=>a.isPlaying));
    if(!path.isPlaying||!mark.isPlaying||!pit.isPlaying)throw new Exception("autoplay");
    still=pit.transform.Find("ApricotPit").localPosition;Time.timeScale=0;
   }
   if(frame==7){
    var err=(pit.transform.Find("ApricotPit").localPosition-still).magnitude;Log("TimeScale zero displacement (m) "+err);Time.timeScale=1;
    if(err>.001f)throw new Exception("pause");
   }
   if(frame>10&&Time.time-start>.41f){
    var err=(pit.transform.Find("ApricotPit").localPosition-still).magnitude;Log("After resume displacement (m) "+err);if(err<.0001f)throw new Exception("resume");
    var b=new MaterialPropertyBlock();foreach(var mr in path.GetComponentsInChildren<MeshRenderer>()){
      mr.GetPropertyBlock(b);b.SetVector("_Wall",new Vector4(0,-1,4,1));mr.SetPropertyBlock(b);
    }
    mark.transform.rotation=lens.transform.rotation;
    lens.Render();var img=new Texture2D(1024,576,TextureFormat.RGB24,false);RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,1024,576),0,0);img.Apply();RenderTexture.active=null;
    File.WriteAllBytes("play.png",img.EncodeToPNG());path.gameObject.SetActive(false);if(path.GetComponentsInChildren<MeshRenderer>().Length>0&&path.gameObject.activeInHierarchy)throw new Exception("interrupt");
    path.gameObject.SetActive(true);path.Rewind();path.Play();path.Sample();Log("Rewind z "+path.transform.Find("Span/Shuttle").localPosition.z);
    Log("Standalone SpringFX PASS");SessionState.SetBool(key,false);EditorApplication.Exit(0);
   }
   frame++;
  }catch(Exception e){Log(e.ToString());SessionState.SetBool(key,false);EditorApplication.Exit(1);}
 }
}
