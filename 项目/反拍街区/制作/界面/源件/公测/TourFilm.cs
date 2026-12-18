using System;
using System.IO;
using UnityEngine;
using UnityEditor;
using UnityEngine.UI;
using System.Linq;
public static partial class Studio {
 static int tourFrame;const int Tfps=30;
 static void TourShot(float sec,Action<float> compose){
   int count=Mathf.RoundToInt(sec*Tfps);
   for(int i=0;i<count;i++){compose(i/(float)Tfps);Canvas.ForceUpdateCanvases();cam.Render();
     RenderTexture.active=rt;var tex=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
     tex.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);tex.Apply(false);RenderTexture.active=null;
     File.WriteAllBytes(Path.Combine(scratch,"Frames",$"tour{tourFrame++:D5}.jpg"),tex.EncodeToJPG(90));UnityEngine.Object.DestroyImmediate(tex);
   }
 }
 static void TourVideoCross(string key,float length,Action src,Action dst,string art,bool reverse=false){
   TourShot(length,t=>{var u=reverse?Mathf.Clamp(length-t,0,length):t;if(u<length*.5f)src();else dst();Drift(key,u,art);});
 }
 static void TourFaces(bool mio,float age,float pose=.3f){
   TourCas(mio?1:0,pose);
   Play("Tour"+(mio?"Mio":"Apai")+"Portrait","Cast/"+(mio?"Mio":"Apai")+"/Plaque/Portrait",age%1.60f);
 }
 static void TourLiveMap(string focus,string mode,float age){
   TourMapProof(focus,mode);
   if(mode=="Route"){
     string k=focus=="Pier"?"Tide":"Sky";Enable("CityMap/Signals/"+k);Enable("CityMap/Signals/"+(k=="Tide"?"Sky":"Tide"),false);
     Play("TourSignal"+k,"CityMap/Signals/"+k,age%1.38f);
     F("CityMap/Pending/Icon").GetComponent<Image>().sprite=S("Disc20");Txt("CityMap/Pending/Name","暂选  /  返场秀");
   }else{Enable("CityMap/Signals/Tide",false);Enable("CityMap/Signals/Sky",false);}
 }
 public static void PublicFilm(){
   Import();OpenProof();Size(1280,720);tourFrame=0;
   TourShot(1.30f,t=>{TourTitleProof(true);Play("TitleIdle","Title",t);});
   TourShot(1.10f,t=>{Page("ConfirmNew");if(t>.58f)MarkTour("ConfirmNew/Replace","ConfirmNew/Cancel","ConfirmNew/Replace");else MarkTour("ConfirmNew/Cancel","ConfirmNew/Cancel","ConfirmNew/Replace");});
   TourShot(.70f,t=>{TourTitleProof(true);MarkTour("Title/TourNav/Start","Title/TourNav/Start","Title/TourNav/Continue");});
   TourVideoCross("TourTitleCast",.82f,()=>TourTitleProof(true),()=>TourFaces(false,0),"TourPhones");
   TourShot(1.40f,t=>TourFaces(false,t));
   TourShot(2.45f,t=>{
     if(t<.30f)TourFaces(true,t,t);else if(t<.53f)TourFaces(false,t-.30f,t-.30f);else TourFaces(true,t-.53f,t<.83f?t-.53f:.30f);
   });
   TourVideoCross("TourCastMioDeal",.76f,()=>TourFaces(true,0),TourRareProof,"TourBat");
   TourShot(1.25f,t=>TourRareProof());
   TourVideoCross("TourDraft2Tide",.68f,TourRareProof,()=>TourLiveMap("Pier","Route",0),"Disc20");
   TourShot(1.55f,t=>TourLiveMap("Pier","Route",t));
   TourShot(1.55f,t=>TourLiveMap("Viaduct","Route",t));
   TourVideoCross("TourDraft2Sky",.68f,TourRareProof,()=>TourLiveMap("Viaduct","Route",0),"Disc20",true);
   TourShot(.70f,t=>TourRareProof());
   TourShot(1.38f,t=>{TourInstalledProof();Play("Install","Acquire",Mathf.Min(1.14f,t));});
   TourShot(2.30f,t=>{var pick=t<.43f?"Early":t<.85f?"OnBeat":t<1.17f?"Late":t<1.52f?"Charging":t<1.84f?"Full":"Sweet";TourHudProof(true,pick);Play("TourOFull","HUD/Overdrive/Ready",t%1.12f);});
   TourShot(1.65f,t=>{TourHudProof(false,null);Enable("HUD/Boss",false);Enable("HUD/Go",false);Enable("HUD/RelayBreak");Play("TourRebroadcast","HUD/RelayBreak",t);});
   TourShot(2.08f,t=>TourSettle(true,Mathf.Min(t,1.43f)));
   TourVideoCross("TourResultMap",.74f,()=>TourSettle(true,1.43f),()=>TourLiveMap("Zero","History",0),"Disc20");
   TourShot(1.45f,t=>TourLiveMap("Zero","History",t));
   CloseProof();Debug.Log("PUBLIC UI FILM "+tourFrame+" frames");
 }
}
