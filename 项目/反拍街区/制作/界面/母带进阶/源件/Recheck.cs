using UnityEditor;
using UnityEngine;
using UnityEngine.UI;
public partial class Booth{
 public static void Tuning(){
 root=PrefabUtility.LoadPrefabContents(U+"BackbeatUI.prefab");
 try{
 for(int h=0;h<3;h++){
 var enter=C("MTEnter"+artists[h]);string local=artists[h]+"/";
 var label=F("MasterTree/"+local+"Detail/Effect");label.sizeDelta=new Vector2(408,125);TextSize(label.GetComponent<Text>(),25,24);
 foreach(string panel in new[]{"Hint","Back","Tickets","Ticket"})
 Curve(enter,panel,"a",0,0,.091f,0,.169f,1);
 for(int j=0;j<3;j++)for(int k=0;k<5;k++){
 int i=j*5+k;int y=312-k*153;float at=Mathf.Max(.056f+.018f*j+.023f*k,h==2?.145f-.01f*j+.009f*k:h==1?.091f:0);string b=local+"Node"+i;
 Curve(enter,b,"a",0,0,at,0,at+.067f,1);Curve(enter,b,"y",0,y+44,at,y+44,at+.092f,y-8,at+.167f,y);
 Curve(enter,b,"sx",0,.66f,at,.66f,at+.093f,1.036f,at+.166f,1);
 }
 EditorUtility.SetDirty(enter);
 }
 PrefabUtility.SaveAsPrefabAsset(root,U+"BackbeatUI.prefab",out bool ok);if(!ok)throw new System.Exception("write");
 }finally{PrefabUtility.UnloadPrefabContents(root);}
 AssetDatabase.SaveAssets();AssetDatabase.Refresh();Render();
 }
}