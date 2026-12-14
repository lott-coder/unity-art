using UnityEngine;
using UnityEditor;
using System.Linq;
public static class InspectSpring {
 public static void Read(){
 var a=Object.Instantiate(Resources.Load<GameObject>("SpringCast/Qinghe"));
 var c=AssetDatabase.LoadAssetAtPath<AnimationClip>("Assets/SpringCast/Motions/Qinghe_ReturnSeed.anim");
 foreach(int f in new int[]{23,24,61,91,92}){c.SampleAnimation(a,f/30f);
 var seed=a.GetComponentsInChildren<SkinnedMeshRenderer>(true).First(b=>b.name=="Offering");
 var bone=a.GetComponentsInChildren<Transform>(true).First(b=>b.name=="FinalSeed");
 Mesh m=new Mesh();seed.BakeMesh(m);
 Debug.Log("OFFER "+f+" on="+seed.gameObject.activeSelf+" "+seed.enabled+" pos="+seed.transform.TransformPoint(m.bounds.center).ToString("F5")+" bone="+bone.position+" "+bone.lossyScale+" bounds="+m.bounds+" mesh="+m.vertexCount+" "+string.Join(",",seed.sharedMaterials.Select(b=>b.name))); }
 }}

