using System;
using System.IO;
using UnityEngine;
using UnityEngine.UI;
using UnityEditor;
public static partial class Studio{
 static void FilmReel(string key,float sec,Action a,Action<float> b,string mark,bool rev=false){
   TourShot(sec,t=>{
     float x=rev?sec-t:t;
     if(x<sec*.50f)a();else b(x-sec*.50f);
     Drift(key,x,mark);
   });
 }
 static void MapFilm(string site,string mode,float t){
   InitMapProof(site,mode);bool route=mode=="Route";if(route){var branch=site=="Pier"?"Tide":"Sky";
    Enable("CityMap/Signals/"+branch);Enable("CityMap/Signals/"+(branch=="Tide"?"Sky":"Tide"),false);Play("TourSignal"+branch,"CityMap/Signals/"+branch,t%1.34f);}
   Play("TourMapFocus","CityMap/Nodes/"+site+"/Mark",Mathf.Min(.3f,t));
 }
 static void StageFilm(bool m,float t){CastProofReel(m,t,t);}
 static void SwitchFilm(bool m,float t,float interval){
   CastProofReel(m,1,t);
   Play(m?"ReelSwitchMio":"ReelSwitchApai","Cast",Mathf.Min(t,interval));
 }
 public static void CityFilm(){
   Import();OpenProof();Size(1280,720);tourFrame=0;
   TourShot(1.03f,t=>{TourTitleProof(false);Play("TitleIdle","Title",t);});
   FilmReel("TourTitleCast",1.18f,()=>TourTitleProof(false),t=>StageFilm(false,t),"TourPhones");
   TourShot(1.22f,t=>CastProofReel(false,1,t+.59f));
   TourShot(.93f,t=>SwitchFilm(true,t,.23f));
   TourShot(.21f,t=>SwitchFilm(false,t,.23f));
   TourShot(.92f,t=>SwitchFilm(true,t,.23f));
   FilmReel("TourCastMioDeal",.87f,()=>CastProofReel(true),t=>TourRareProof(),"TourBat");
   TourShot(.68f,t=>TourRareProof());
   FilmReel("TourDraft2Tide",1.06f,TourRareProof,t=>MapFilm("Pier","Route",t),"Disc20");
   TourShot(1.49f,t=>MapFilm("Pier","Route",t+.53f));
   TourShot(1.48f,t=>MapFilm("Viaduct","Route",t));
   FilmReel("TourDraft2Sky",1.06f,TourRareProof,t=>MapFilm("Viaduct","Route",.68f),"Disc20",true);
   TourShot(.48f,t=>TourRareProof());
   TourShot(.72f,t=>Page("ConfirmNew"));
   FilmReel("ReelConfirmCastMio",1.06f,()=>Page("ConfirmNew"),t=>StageFilm(true,t),"TourBat");
   TourShot(.92f,t=>CastProofReel(true,1,t+.53f));
   FilmReel("ReelCastMioPractice",.80f,()=>CastProofReel(true),t=>TourHudProof(true,"Sweet"),"TourBat");
   TourShot(.76f,t=>TourHudProof(true,"Sweet"));
   FilmReel("TourFightMap",.82f,()=>TourHudProof(false,null),t=>MapFilm("Pier","Fight",t),"TourPhones");
   TourShot(1.29f,t=>MapFilm("Pier","Fight",t+.41f));
   TourShot(.88f,t=>TourTitleProof(true));
   FilmReel("TourTitleMap",1.23f,()=>TourTitleProof(true),t=>MapFilm("Street","Preview",t),"TourPhones");
   TourShot(1.30f,t=>MapFilm("Street","Preview",t+.62f));
   CloseProof();Debug.Log("CITY PRESS FILM "+tourFrame+" frames");
 }
}
