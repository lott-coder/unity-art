using UnityEngine;
using UnityEditor;
using System;
using System.Linq;
using System.IO;
using System.Text;
using System.Collections.Generic;
using Object = UnityEngine.Object;
public static partial class Proof
{
 static Mesh shell; static SkinnedMeshRenderer skin;
 static void Bake(GameObject g){
  skin=g.GetComponentInChildren<SkinnedMeshRenderer>();skin.enabled=false;
  var go=new GameObject("Still");go.transform.SetParent(skin.transform,false);shell=new Mesh();go.AddComponent<MeshFilter>().sharedMesh=shell;
  go.AddComponent<MeshRenderer>().sharedMaterial=skin.sharedMaterial;
 }
 static void Dump(Camera c,string path) {
  skin.BakeMesh(shell);shell.bounds=new Bounds(Vector3.zero,Vector3.one*14);c.Render();RenderTexture.active=screen;tex.ReadPixels(new Rect(0,0,tex.width,tex.height),0,0);tex.Apply();RenderTexture.active=null;
  File.WriteAllBytes(path,tex.EncodeToJPG(96));
 }
 public static void Poses() {
  CameraSet(560,448);var margins=new StringBuilder();var report=new StringBuilder();
  Directory.CreateDirectory("contact");
  for(int i=0;i<5;i++){
   Look(i,-37);
   var g=Spawn(i);Bake(g);var renderer=g.GetComponentInChildren<SkinnedMeshRenderer>();var mesh=new Mesh();var vs=new List<Vector3>();
   var cast=Get(g,"FX_Cast");var hit=Get(g,"FX_Hit");var baseBone=Get(g,"Base");
   foreach(var cut in Cuts(ids[i])){
    var c=cut.name;var count=cut.end-cut.start;
    float lowest=10,highest=-10,equal=0;int frame=-1;string bone="";
    var ws=renderer.sharedMesh.boneWeights;var bones=renderer.bones;
    var first=new List<Vector3>();float side=100000,head=100000;
    var angle=Quaternion.LookRotation(new Vector3(-.41f,1.11f,-.94f)-new Vector3(6.02f,1.05f,-3.82f));
    var mat=Matrix4x4.TRS(new Vector3(6.02f,1.05f,-3.82f),angle,Vector3.one).inverse*Matrix4x4.TRS(Vector3.forward*2.5f,Quaternion.Euler(0,180,0),Vector3.one);
    float focal=540/Mathf.Tan(44.5f*.5f*Mathf.Deg2Rad);
    for(int j=0;j<=count;j++) {
     Set(g,c,j/30f);renderer.BakeMesh(mesh);mesh.GetVertices(vs);
     var m=renderer.transform.localToWorldMatrix;
     if(baseBone.position.magnitude>.0001f||g.transform.position.magnitude>.0001f)throw new Exception("drift "+c);
     for(int p=0;p<vs.Count;p++) {
      var v=m.MultiplyPoint3x4(vs[p]);
      if(i==4) {var pr=mat.MultiplyPoint3x4(v);side=Mathf.Min(side,960-focal*pr.x/pr.z);head=Mathf.Min(head,540-focal*pr.y/pr.z);}
      if(j==0)first.Add(v);
      if(j==count)equal=Mathf.Max(equal,(first[p]-v).sqrMagnitude);
      if(v.y<lowest){lowest=v.y;frame=j;bone=bones[ws[p].boneIndex0].name;}
      highest=Mathf.Max(highest,v.y);
     }
     if(c.StartsWith("M")?(j==12||j==15||j==24):(j==0||j==2||j==4||j==count/2||j==count))
      Dump(cam,"contact/"+i+"_"+c+"_"+j+".jpg");
    }
    if(i==4)margins.AppendLine($"{c},{side:F2},{head:F2}");
    report.AppendLine($"{ids[i]} {c} {lowest:F3} {frame} {bone} max {highest:F3} seam {Mathf.Sqrt(equal):F5}");
   }
   Log("proof "+ids[i]);Object.DestroyImmediate(g);Object.DestroyImmediate(mesh);
  }
  File.WriteAllText("margins.csv","clip,rightPx,topPx\\n".Replace("\\n","\n")+margins.ToString());File.WriteAllText("contact/mesh.txt",report.ToString());
 }
}



