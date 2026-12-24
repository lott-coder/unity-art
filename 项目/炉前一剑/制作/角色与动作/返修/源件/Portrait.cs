using UnityEngine;
using UnityEditor;
using System.IO;
using Obj=UnityEngine.Object;
public static partial class Review {
 static void Look(Vector3 aim,float angle,float up,float distance,float fov,string path){
  var direction=Quaternion.Euler(up,angle,0)*Vector3.forward;
  lens.fieldOfView=fov;lens.transform.SetPositionAndRotation(aim-distance*direction,Quaternion.LookRotation(direction));RefreshCPU(p);RefreshCPU(b);lens.Render();Snap(path);
 }
 public static void Fitting(){
  Boot(1536,1024);
  for(int i=0;i<2;i++){
   if(i==1){
    Obj.DestroyImmediate(p);Obj.DestroyImmediate(b);
    p=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/First/Shijian.prefab"));
    b=Obj.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Game/Art/First/Xuanzhen.prefab"));
   }
   p.transform.position=new Vector3(-2,0,0);b.transform.position=new Vector3(2,0,0);
   Sample(p,"Ready",0);Sample(b,"Guard",0);
   Look(p.transform.position+new Vector3(0,1.345f,0),146,4,2.23f,31,"Collar"+i);
   Look(p.transform.position+new Vector3(0,1.02f,0),-13,9,2.97f,38,"Back"+i);
   Look(p.transform.position+new Vector3(-.41f,.87f,.153f),135,7,1.53f,16,"Palm"+i);
   Look(b.transform.position+new Vector3(0,1.61f,0),161,4,2.62f,32,"Gaze"+i);
   Look(b.transform.position+new Vector3(.13f,1.22f,.4f),-131,18,1.56f,22,"Hands"+i);
   Sample(b,"Crush",866);Look(b.transform.position+new Vector3(0,1.63f,0),-91,7,3.28f,35,"Yoke"+i);
   Sample(p,"Guard",200);Look(p.transform.position+new Vector3(.16f,1.21f,.39f),114,9,2.08f,28,"GuardHands"+i);
  }
 }
}
