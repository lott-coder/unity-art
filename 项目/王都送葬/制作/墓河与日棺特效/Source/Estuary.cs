// Original VFX source for Grave River. Editor-only art workstation.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using P=UnityEngine.ParticleSystem;
using C=UnityEngine.ParticleSystem.MinMaxCurve;
using V=UnityEngine.Vector3;
using U=UnityEngine.Object;
public static partial class Chimes {
    static string[] fresh={"Breach","Ferry","Fleck","Knot","Pierce","Rill","Spray","Thorn","Toll","Vesper","Writ"};
    const string sea="8cd6df", pearl="d3edeb", red="ff573a", flame="ff9a62", wine="dc3c35", verd="97ccbe";
    static void Flat(P s,float w,float h){
        var m=s.main;m.startSize3D=true;m.startSizeX=w;m.startSizeY=h;m.startSizeZ=1;
    }
    static P Box(P s,float x,float y,float z){
        var b=s.shape;b.enabled=true;b.shapeType=ParticleSystemShapeType.Box;b.rotation=V.zero;b.scale=new V(x,y,z);return s;
    }
    static P Tile(string key,string tex,V offset,string tint,float alpha,float w,float h,float t,float d=0,
          bool follow=false,bool plane=true,float angle=0,float turn=0,int order=0){
        var s=Layer(key,tex,tint,1,t,w,alpha,d,plane:plane,local:follow,angle:angle,turn:turn,offset:offset,order:order);
        Flat(s,w,h);Size(s,0,1,1,1);
        if(repeat){Fade(s,"ffffff",0,.87f,.48f,1,1,.87f);}
        return s;
    }
    static P Splash(string key,int count,float x,float span,V o,float speed,float life,float del,float scale=.049f){
        var s=Layer(key,"Fleck",pearl,count,life,scale,.83f,del,speed,.02f,gravity:1.05f,jitter:70f,turn:2,cone:70,offset:o);
        if(x>0)Box(s,x,.025f,span);
        Size(s,0,.65f,.16f,1,.6f,.57f,1,.03f);
        Fade(s,"87b4cc",0,.2f,.12f,1,.73f,.82f,1,0);return s;
    }
    static void River(){
        Begin("Riverbed",true);
        var floorA=Tile("SunkenWest","Rill",new V(-13,4.069f,105.5f),sea,.53f,5.48f,11.6f,3.6f,follow:true);
        var floorB=Tile("Confluence","Rill",new V(-6,4.069f,114),sea,.51f,6.14f,20.8f,4.1f,follow:true,angle:90);
        Tile("Slipway","Rill",new V(0,4.07f,112.4f),verd,.27f,6.1f,3.7f,4.34f,follow:true);
        for(int k=0;k<2;k++){
            var s=Box(Layer(k==0?"SiltWest":"SiltNorth","Flint",sea,9,2.87f,.041f,.67f,
                velocity:.08f,radius:.02f,jitter:180,rate:8f,offset:k==0?new V(-13,4.17f,105.5f):new V(-6,4.17f,114)),k==0?4:18,.08f,k==0?10:4);
            Drift(s,.125f);Turb(s,.12f);
        }
        Begin("Refuge",true);
        var t=Tile("CornerSilver","Knot",V.up*.066f,verd,.41f,5.66f,6.73f,3.7f,follow:true);
        Fade(t,"ffffff",0,.58f,.6f,1,1,.58f);
        for(int j=-1;j<=1;j+=2){
            var s=Box(Layer("Quiet"+j,"Fleck",pearl,2,1.95f,.049f,.65f,velocity:.04f,offset:new V(2.1f*j,.06f,0),jitter:160,rate:3),
                .16f,.025f,4.6f);
            Drift(s,.19f);Fade(s,"96c0d1",0,0,.34f,1,1,0);
        }
        Begin("Swell");
        for(int k=-1;k<=1;k+=2){
            var t0=k*.082f+.23f;
            var line=Tile("Withdrawing"+k,"Spray",new V(k*3.49f,.071f,k*.51f-.39f),sea,.58f,11.26f,2.95f,2.2f-t0,t0,
                follow:true,angle:90*k+7);
            Fade(line,"eefaff",0,0,.26f,.43f,.62f,.72f,.89f,1,1,0);Drift(line,0,-1.24f*k,.45f);
            var s=Box(Layer("Froth"+k,"Fleck",pearl,29,1.34f,.089f,.89f,.57f+t0,.21f,.031f,jitter:180,turn:2.34f,
                offset:new V(2.93f*k,.09f,-.53f)),1.83f,.024f,9.64f);
            Drift(s,.04f,-1.62f*k,.71f);Turb(s,.075f);Streak(s,.55f,.15f);
        }
        var web=Tile("Current","Rill",new V(0,.064f,0),sea,.53f,8,11.65f,2.18f,follow:true);
        Fade(web,"bdeefd",0,0,.58f,.39f,.9f,1,1,0);
        Begin("Surge");
        for(int i=-1;i<=1;i++){
            float d=i==1?0:i==0?.042f:.116f;
            var loc=new V(i==0?-.51f:.42f*i,.063f,i*3.67f+.42f);
            var s=Tile("Comb"+i,"Spray",loc,pearl,i<0?.34f:.53f,7.97f-.53f*i,3.11f,.618f,d,follow:true,angle:i==0?-8:12*i);
            Drift(s,0,0,-2.41f);Fade(s,"7ba7be",0,.48f,.128f,1,.47f,.71f,1,0);
            s=Tile("Curl"+i,"Breach",loc+new V(-i*.54f,.089f,.071f),sea,i<0?.32f:.53f,6.36f,.73f,.425f,d,follow:true,plane:false);
            Drift(s,.043f,0,-2.81f);Fade(s,"b7e1f4",0,.22f,.2f,1,.56f,.62f,1,0);
            s=Splash("Drops"+i,37,7.39f,1.52f,loc,1.78f,.45f,d,.074f);Drift(s,.22f,0,-2.72f);
        }
        Begin("Wade");
        Wave(.99f,.54f,sea,.61f,.042f);
        var a=Splash("Slap",13,0,0,V.up*.039f,1.74f,.41f,0,.049f);Drift(a,.17f,0,-.6f);
        Begin("OarHit");
        Wave(1.8f,.55f,pearl,.82f);
        a=Tile("Spritz","Breach",new V(0,.14f,.11f),pearl,.64f,1.22f,.84f,.38f,plane:false,angle:-8);
        Drift(a,.36f,.03f,.54f);
        a=Splash("OarScatter",22,0,0,V.up*.13f,2.84f,.54f,.009f,.065f);Drift(a,.35f,.31f,1.7f);
        Begin("Sluice");
        for(int i=-1;i<=1;i++){
            var v=new V(2.32f*i,.17f,.2f);
            var s=Tile("Spill"+i,"Breach",v,pearl,.65f,2.73f,2.15f,1.34f,.13f*(i+1),plane:false);
            Drift(s,0,0,1.89f);Size(s,0,.19f,.34f,1,1,1.23f);
            s=Splash("Jet"+i,44,1.38f,.35f,v,3.7f,1.22f,.13f*(i+1),.106f);Drift(s,.61f,0,3.24f);
            s=Dust(7,1.48f,1.8f,.31f,.58f,.29f,.033f,.34f,v,53,"c4e3eb");Drift(s,.33f,0,2.4f);
        }
        Begin("Ebb");
        for(int i=0;i<4;i++){
            var s=Tile("Drawdown"+i,"Spray",new V(-7,.078f,95.2f+i*6.6f),sea,.69f,17,5.64f,4.5f-i*.19f,.19f*i,follow:true,angle:i%2==0?7:-4);
            Drift(s,0,2.75f,-.48f);Fade(s,"a6d8e6",0,.28f,.26f,1,.58f,.71f,1,0);
            var q=Box(Layer("Flotsam"+i,"Fleck",pearl,36,3.34f,.12f,.83f,.09f*i,.1f,.01f,
                offset:new V(-9,.1f,96.2f+i*6.27f),local:true,jitter:130,turn:1.32f),16,.08f,4.65f);
            Drift(q,0,3.36f,-.52f);Turb(q,.13f);
        }
    }
    static void Mark(int k,float delay,float y,float length,float speed,string tint,float life,V anchor=default,bool follow=false){
        var p=Tile("Barb"+idx,"Thorn",anchor+new V(.237f*k,y,.024f),tint,.97f,.71f,length,life,delay,follow, false,
            angle:k*(follow?42f:8.3f),order:3);
        Drift(p,speed);Size(p,0,.42f,.17f,1,.54f,.95f,1,.58f);Fade(p,"f77556",0,.38f,.12f,1,.64f,.94f,1,0);
    }
    static void Oath(){
        Begin("OathSeed");
        Inward(13,.72f,.23f,.045f,flame);
        var s=Tile("Cross","Vesper",V.zero,red,.9f,1.14f,.93f,.34f,.047f,plane:false,turn:1.16f,order:3);
        Size(s,0,1.22f,.52f,.74f,1,.37f);
        Begin("OathStar",true);
        Sustain("Pit","Umbra","ffffff",.86f,1.41f,1,0,0,false,1);
        Sustain("Garnet","Vesper","ff7347",1.04f,1.52f,.99f,0,0,false,3);
        Sustain("Smoulder","Glow","e63417",1.62f,.98f,.52f,0,0,false,-2);
        s=Tile("FourCuts","Knot",V.down*.77f,red,.79f,1.66f,1.66f,1.93f,follow:true,turn:1.626f);
        s=Layer("Grit","Fleck",flame,2,.71f,.045f,.9f,velocity:.17f,radius:.28f,gravity:.15f,jitter:180,turn:3,local:true,rate:14);
        Begin("StarSnap");
        s=Tile("Fold","Vesper",V.zero,flame,.9f,1.84f,1.02f,.27f,plane:false,turn:-2.41f,order:4);
        Size(s,0,1,.75f,.49f,1,.08f);Inward(16,.85f,.264f,.053f,red);
        Begin("OathBurst");
        s=Tile("Rupture","Vesper",V.zero,red,1,1.86f,1.57f,.44f,plane:false,turn:1.72f,order:2);
        Size(s,0,.16f,.31f,.87f,.71f,1,1,1.27f);Flash(1.46f,flame,.69f,.016f,7);
        s=Spray(29,6.52f,.053f,.58f,red,1.28f,0,.015f,.21f);Brake(s,1.46f,.18f);
        Wave(4.92f,.62f,red,.91f,-.78f);
        s=Layer("Clinker","Spall","9e5746",22,.66f,.132f,1,.03f,3.67f,.108f,0,1.33f,jitter:180,turn:5);
        Begin("OathPass");
        s=Layer("Edge","Pierce","ff875e",1,.27f,1.52f,.96f,angle:23,turn:-1.66f,local:true);
        s=Layer("Drag","Fleck",red,4,.27f,.049f,.94f,velocity:.41f,radius:.16f,jitter:170,turn:3);
        var m=s.main;m.duration=.33f;m.maxParticles=26;var em=s.emission;em.rateOverTime=53;
        Drift(s,.18f,0,-2.58f);Streak(s,1.05f,.53f);
        s=Layer("Return","Wake",wine,1,.19f,1.47f,.94f,.23f,angle:-34,turn:-1.84f);
        Begin("OathDraw");
        s=Layer("Scrape","Pierce","f8b187",1,.52f,1.78f,.95f,angle:-62,local:true,turn:1.07f);
        s=Spray(18,2.61f,.047f,.75f,gold,1.08f,.13f,.056f,.13f);Drift(s,.78f,.71f,-.11f);
        s=Dust(5,.67f,.57f,.36f,.72f,.049f,0,.029f);Drift(s,-.28f);Turb(s,.21f);
        Begin("OathBrace",true);
        s=Tile("IronClasp","Knot",V.up*.067f,"c2c7c8",.83f,2.59f,2.41f,1.15f,follow:true,angle:90);
        Size(s,0,.95f,.53f,.88f,1,.95f);
        s=Tile("Shin","Knot",V.up*.16f,"b4bcce",.61f,2.01f,2.25f,1.15f,follow:true,angle:90);
        Size(s,0,1,.53f,.86f,1,1);
        s=Layer("ColdRasp","Spall","d7ba92",3,.52f,.072f,.91f,velocity:.65f,radius:.49f,lift:.065f,gravity:.27f,jitter:160,local:true,cone:26,rate:19,turn:3.4f);
        Begin("OathBorrow");
        for(int k=-1;k<=1;k++)Mark(k,.018f+.084f*(k+1),2.18f,k==0?1.69f:1.31f,-1.89f,k==0?flame:red,.52f,new V(.318f,.06f,-.47f));
        s=Tile("BloodIron","Knot",V.up*.077f,red,.88f,2.47f,2.59f,.61f,angle:90);
        Size(s,0,1,.35f,.76f,1,.32f);
        s=Spray(19,2.34f,.048f,.54f,red,1.39f,1.79f,.098f,.19f);Drift(s,-1.58f);
        Begin("OathHeld",true);
        for(int k=-1;k<=1;k++){
            s=Tile("Seal"+k,"Thorn",new V(k*.119f,k==0?-.07f:0,0),k==0?"ff996a":red,.97f,.32f,k==0?.73f:.54f,1.29f,follow:true,plane:false,angle:k*7,order:3);
        }
        Sustain("Coal","Glow",wine,.84f,.89f,.58f,0,0,false,-1);
        s=Layer("Dross","Fleck",red,2,.55f,.042f,.91f,velocity:.21f,radius:.14f,gravity:.28f,jitter:175,local:true,rate:8,turn:4.5f);
        Begin("OathLose");
        for(int k=-1;k<=1;k+=2){
            s=Tile("Splinter"+k,"Pierce",new V(.63f*k,.088f,.029f),"acafad",.79f,1.39f,.42f,.285f,angle:k*53,turn:2.67f*k);
            Size(s,0,.81f,.34f,1,1,.26f);Drift(s,-.12f,k*2.39f,-.24f);
            s=Box(Layer("Lost"+k,"Fleck","bab4af",15,.48f,.095f,.93f,velocity:.49f,radius:.14f,gravity:.42f,jitter:176,
              offset:new V(.68f*k,.31f,0),turn:5.31f),.18f,.39f,.73f);Drift(s,-.42f,k*1.68f);Streak(s,.62f,.19f);
        }
        s=Stones(14,.45f,.109f,1.42f,.81f,.085f,.82f);
        Begin("OathThreat");
        for(int k=-1;k<=1;k++)Mark(k,.043f*(k+1),.53f,k==0?1.8f:1.36f,-.8f,k==0?"ffb279":red,.71f,V.zero,true);
        s=Tile("Crossbar","Pierce",new V(0,.37f,0),"ff703d",.91f,1.77f,1.82f,.78f,.018f,true,false,angle:2,turn:-.19f);
        Size(s,0,.14f,.46f,1,.76f,1,1,.036f);
        s=Inward(27,.76f,.54f,.05f,red,.9f,0,.097f);
        s=Layer("Smoulder","Glow",wine,1,.78f,1.31f,.74f,local:true);
        Fade(s,"ffffff",0,0,.69f,.68f,.93f,1,1,0);
        s=Layer("Shear","Pierce",flame,1,.23f,1.78f,.88f,.55f,angle:88,local:true);
        Begin("OathCrash");
        for(int i=-1;i<=1;i++){
            var a=new V(i*.64f,.019f,1.29f-.32f*Mathf.Abs(i));
            s=Tile("Break"+i,"Thorn",a+V.up*.043f,i==0?flame:red,.95f,1.72f,4.17f,.48f,.018f*(i+1),angle:-i*24);
            Size(s,0,.3f,.21f,.94f,.69f,1,1,1.07f);
            s=Dust(8,.72f,1.11f,.59f,1.17f,.34f,.075f,.04f,a,67,"c89383");Drift(s,.016f,1.6f*i,1.67f);
        }
        s=Stones(31,.67f,.187f,4.51f,.35f,.064f,1.37f);Drift(s,.41f,0,1.51f);
        s=Spray(22,5.25f,.06f,.51f,red,1.06f,.134f,.008f,.22f,71,.19f);Brake(s,1.62f);
        Flash(1.63f,flame,.81f,.01f,88,.51f);
    }

    static void Arts(){
        Begin("Reap");
        var s=Tile("ArcingEdge","Writ",V.up*1.02f,"efd9ad",.71f,4.74f,4.74f,.39f,turn:11.4f);
        Fade(s,"d49568",0,.21f,.18f,.92f,.46f,1,.79f,.44f,1,0);Size(s,0,.68f,.4f,.96f,1,1.05f);
        s=Tile("ColdBack","Writ",V.up*.89f,"b9d4e5",.35f,4.55f,4.55f,.36f,.059f,angle:168,turn:10.74f);
        Size(s,0,.73f,.52f,1,1,1.09f);
        s=Layer("EdgeLeaves","Fleck","e2bc88",26,.44f,.057f,.86f,.059f,1.28f,1.44f,.83f,.62f,jitter:180,cone:86,turn:5.3f);
        var sh=s.shape;sh.radiusThickness=.19f;var v=s.velocityOverLifetime;v.enabled=true;v.orbitalY=1.13f;
        Streak(s,1.12f,.23f);
        s=Dust(9,.52f,.62f,.27f,1.18f,1.36f,.13f,.041f);Turb(s,.32f);
        Begin("Stitch");
        s=Tile("Eye","Pierce",V.zero,"b3daef",.91f,.95f,.65f,.137f,plane:false,angle:-17,turn:.96f);
        Size(s,0,.39f,.31f,1,1,.79f);Drift(s,0,.15f,1.61f);
        s=Spray(4,1.64f,.026f,.178f,ice,.45f,0,.02f,.21f);Drift(s,0,0,2.47f);
        Begin("StitchEnd");
        s=Tile("Finish","Pierce",V.zero,frost,.99f,1.42f,1.21f,.236f,plane:false,angle:17,turn:.81f);
        s=Tile("Lock","Pierce",V.up*.046f,straw,.78f,.71f,.52f,.172f,.033f,plane:false,angle:-54,turn:.82f);
        s=Spray(8,2.1f,.035f,.29f,ice,.46f,0,.038f,.18f);Drift(s,.32f,0,1.96f);
        Begin("Repulse");
        s=Tile("Belfry","Toll",V.up*.42f,"a9d7fd",.81f,4.2f,4.2f,.439f,turn:.72f);
        Size(s,0,.13f,.33f,.75f,.68f,.94f,1,1.09f);Fade(s,"aca0fd",0,.48f,.13f,.92f,.41f,1,1,0);
        s=Wave(4.71f,.535f,"91b7ed",.86f,.067f,.05f);
        s=Layer("Spokes","Fleck",ice,29,.48f,.044f,.86f,.017f,5.9f,.09f,.51f,.32f,cone:86);
        sh=s.shape;sh.radiusThickness=.13f;Streak(s,1.17f,.17f);
        s=Layer("Pulse","Glow",ice,1,.21f,1.29f,.51f,lift:.68f);
        s=Dust(11,.57f,.83f,.37f,1.91f,.86f,.16f,.049f,default,73,"b0b7c1");
    }
    static void Endings(){
        Begin("CityDust");
        for(int i=0;i<3;i++){
            var s=Box(Layer("Votive"+i,i==1?"Flint":"Fleck",i==1?"ffcf83":"fae0a9",i==2?96:125,11.76f,.081f+i*.025f,i==1?.97f:.79f,
                delay:i*.17f,velocity:.14f,radius:.02f,jitter:175,turn:.83f,offset:new V(0,4.16f+i*1.73f,1.09f+i*1.18f)),
                18.21f,6.5f,9.87f);
            var m=s.main;m.startLifetime=new C(8.81f,11.62f);
            var v=s.velocityOverLifetime;v.enabled=true;v.y=new C(1,Curve(0,.056f,.28f,-.013f,.56f,-.43f,.92f,-1.21f,1,-1.38f));
            v.x=new C(1,Curve(0,.29f,.43f,.051f,1,0));v.z=new C(1,Curve(0,-.33f,.52f,-.09f,1,.021f));
            var n=s.noise;n.enabled=true;n.quality=ParticleSystemNoiseQuality.Medium;n.strength=new C(.34f,Curve(0,1,.44f,.43f,.88f,.1f,1,0));
            n.frequency=.56f;n.scrollSpeed=.21f;
            Fade(s,"e88b44",0,0,.14f,.86f,.35f,1,.67f,.81f,.9f,.36f,1,0);
            Size(s,0,.71f,.22f,1,.83f,.81f,1,.29f);
        }
        var a=Box(Layer("Cinders","Marl","d4b69b",14,9.69f,4.74f,.18f,.28f,.11f,.01f,offset:new V(0,2.14f,2),jitter:120,turn:.12f),16.31f,1.19f,5.81f);
        Drift(a,-.15f,.23f);
        Fade(a,"d5c4bd",0,0,.21f,.9f,.41f,1,.74f,.38f,1,0);
        Begin("CityBell");
        a=Tile("ReturningCircle","Toll",V.back*.84f,"ffda89",.74f,15.17f,15.17f,2.79f,plane:false,turn:.065f);
        Size(a,0,.24f,.52f,.91f,1,1.18f);Fade(a,"d5a271",0,0,.19f,1,.56f,.65f,1,0);
        a=Tile("Echo","Hollow",V.down*1.06f,gold,.59f,10.72f,10.72f,3.19f,.41f);
        Size(a,0,.18f,.41f,.84f,1,1);
        a=Box(Layer("LastFlakes","Fleck",straw,53,3.24f,.114f,.91f,.12f,.39f,.1f,gravity:.087f,jitter:170,turn:1.12f),3.1f,1.71f,2.5f);
        Turb(a,.24f,.61f);
        Begin("CastOff");
        a=Wave(20.73f,3.92f,"88b6c7",.72f,.16f);
        for(int j=-1;j<=1;j+=2){
            var loc=new V(j*3.64f,.27f,0);
            a=Tile("Port"+j,"Spray",loc,sea,.85f,7.42f,3.8f,2.87f,.31f,angle:j*23);
            Drift(a,-.045f,j*1.28f,-.21f);
            a=Tile("Spindrift"+j,"Breach",loc,pearl,.44f,7.12f,1.06f,1.72f,.17f,plane:false);Drift(a,0,j*1.17f,0);
            a=Splash("Spray"+j,59,4.76f,1.11f,loc,4.33f,1.48f,.06f,.13f);Drift(a,.55f,j*.98f,-.52f);
        }
        Begin("SeaWake",true);
        a=Tile("Wake","Ferry",new V(0,.19f,-7.15f),sea,.51f,12.1f,17.4f,3.79f,follow:true,angle:180);
        a=Tile("Silver","Ferry",new V(0,.196f,-6f),pearl,.29f,10.12f,13.8f,2.68f,follow:true,angle:177);
        for(int j=-1;j<=1;j+=2){
            a=Layer("Bow"+j,"Spray",sea,1,3.22f,4.51f,.41f,velocity:.16f,radius:.42f,jitter:13,
                offset:new V(j*1.52f,.16f,.47f),rate:2.6f,plane:true);
            Drift(a,0,j*.82f,-1.84f);Fade(a,"c5dce7",0,.081f,.28f,1,.72f,.54f,1,0);
        }
        Begin("SeaGleam");
        a=Tile("GoldThread","Glint",new V(0,.57f,0),"ffd3a1",.61f,18.61f,4.6f,5.67f,plane:false);
        Size(a,0,.31f,.21f,1,.71f,.79f,1,.16f);
        a=Tile("Rift","Rill",new V(0,.217f,-6.9f),gold,.48f,6.17f,19.5f,6.29f);
        Size(a,0,.17f,.31f,.97f,.8f,.63f,1,.16f);
        a=Box(Layer("Horizon","Fleck","ffe0b1",89,5.73f,.138f,.86f,velocity:.44f,radius:.01f,jitter:172,offset:new V(0,.43f,-1.88f),turn:2.2f),
            14.69f,.57f,5.8f);Drift(a,.13f,.17f,1.48f);Turb(a,.36f,.4f);
    }
    public static void Bake(){
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);Import();
        River();Oath();Arts();Endings();Flush();
        AssetDatabase.SaveAssets();AssetDatabase.Refresh();
        if(ids.Count!=29)throw new Exception("Unexpected count "+ids.Count);
        File.WriteAllLines("Evidence/order.txt",ids);File.WriteAllLines("Evidence/new.txt",fresh);
        Debug.Log("PassFX river "+ids.Count);
    }
}
