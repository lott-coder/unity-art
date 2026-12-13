// Offline art station only. No custom MonoBehaviour or runtime shader required.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using UnityEditor;
using UnityEngine;
using static UnityEngine.Mathf;
using V = UnityEngine.Vector3;
using U = UnityEngine.Vector2;
using C = UnityEngine.Color;
using Obj = UnityEngine.Object;
public static partial class Splice {
    public const string Root="Assets/Tide/Art/VFX/";
    const float Tau=PI*2;
    static V X=V.right,Y=V.up,Z=V.forward,O=V.zero;
    static float sat(float f)=>Clamp01(f);
    static float s(float a,float b,float t)=>sat((t-a)/(b-a));
    static float ease(float a,float b,float t)=>SmoothStep(0,1,s(a,b,t));
    static float outq(float t)=>1-(1-sat(t))*(1-sat(t));
    static float bell(float t)=>Sqrt(Max(0,Sin(PI*sat(t))));
    static float grow(float t,float peak=.22f,float end=1)=>outq(t/peak)*(1-ease(peak,end,t));
    static float hash(int i,int k=0){var h=Sin(8.33f*i+39.19f*k+5.49f)*1823.18f;return h-Floor(h);}
    static V xy(float a)=>X*Cos(a)+Y*Sin(a);
    static V xz(float a)=>X*Cos(a)+Z*Sin(a);
    static V yz(float a)=>Y*Cos(a)+Z*Sin(a);
    static C col(int rgb,float a=1)=>new C(((rgb>>16)&255)/255f,((rgb>>8)&255)/255f,(rgb&255)/255f,a);
    static C alpha(C c,float a){c.a=a;return c;}
    static C mix(C a,C b,float t)=>C.Lerp(a,b,t);
    static C Ink=col(0x132449),Port=col(0x164274),Red=col(0xfe3825),Wine=col(0x981b40),Orange=col(0xff772b),Amber=col(0xffb52f),Gold=col(0xffdf69),White=col(0xfffce6),Ivory=col(0xffedbb),Cyan=col(0x4bf7ef),Teal=col(0x00bbbd),Jade=col(0x47ffc3),Blue=col(0x2987fb),Sky=col(0x87efff),Violet=col(0xae9cff);
    class Plate {
        public List<V> p=new List<V>();
        public List<U> uv=new List<U>();
        public List<Color32> colors=new List<Color32>();
        public List<int> tri=new List<int>();
        static U uvp(int tile, float u,float v){
            if(tile<0)return new U(.75f,.625f);
            return new U((512*(tile%2)+9+494*sat(u))/1024f,1-(256*(tile/2)+9+238*sat(v))/1024f);
        }
        public void put(V v,C c,int tile=-1,float u=0,float w=0){p.Add(v);colors.Add(c);uv.Add(uvp(tile,u,w));}
        public void join(){int n=p.Count-4;tri.AddRange(new[]{n,n+1,n+2,n+2,n+1,n+3});}
    }
    static Plate b;
    // x,y are half-axes. Texture top edge runs in +x.
    static void card(V p,V x,V y,C c,int tile=-1){
        b.put(p-x+y,c,tile,0,0);b.put(p-x-y,c,tile,0,1);b.put(p+x+y,c,tile,1,0);b.put(p+x-y,c,tile,1,1);b.join();
    }
    static void lash(V p,V length,V width,C ca,C cb,float bias=.58f){
        b.put(p-length,ca);b.put(p+length*(2*bias-1)+width,ca);b.put(p+length*(2*bias-1)-width,cb);b.put(p+length,cb);b.join();
    }
    static void sparkle(V p,float size,C c,float angle=0,float squeeze=.6f){
        V x=xy(angle),y=xy(angle+PI/2);
        lash(p,x*size*squeeze,y*(size*.072f),c,c,.5f);lash(p,y*size,x*(size*.115f),c,c,.5f);
        lash(p,y*(size*.23f),x*(size*.19f),c,White,.5f);
    }
    static void gleam(V p,float size,C c,float aspect=1,float angle=0){
        card(p,xy(angle)*(size*aspect),xy(angle+PI/2)*size,c,3);
    }
    static void band(int n,Func<float,V> upper,Func<float,V> lower,C top,C bottom,int tile=-1, float repeats=1){
        for(int i=0;i<n;i++){
            float u=(float)i/n,v=(float)(i+1)/n;
            float x=repeats*u-Floor(repeats*u+.0001f);
            b.put(upper(u),top,tile,x,0);b.put(lower(u),bottom,tile,x,1);
            b.put(upper(v),top,tile,x+repeats/n,0);b.put(lower(v),bottom,tile,x+repeats/n,1);b.join();
        }
    }
    static void arc(V p,V ux,V uy,float a,float sweep,float radius,float w,C outer,C inner,int n=16,int texture=-1,float curve=0){
        V point(float u,float h){float f=a+sweep*u; return p+(Cos(f)*ux+Sin(f)*uy)*(radius+curve*u+h*w*bell(u));}
        band(n,u=>point(u,.5f),u=>point(u,-.5f),outer,inner,texture);
    }
    static void ring(V p,V ux,V uy,float angle,float radius,float w,C outer,C inner,int n=32,int texture=-1,float repeat=1){
        V point(float u,float h){float f=angle+Tau*u;return p+(Cos(f)*ux+Sin(f)*uy)*(radius+h*w);}
        band(n,u=>point(u,.5f),u=>point(u,-.5f),outer,inner,texture,repeat);
    }
    // A dense leading edge, shorter line on its shadow side, no ambient lighting.
    static void starburst(float t,int count,float scale,C cold,C hot,V offset,int seed=0,float tilt=0,float biasZ=0) {
        for(int i=0;i<count;i++) {
            float a=Tau*(i+hash(i,seed)*.82f)/count+tilt;
            V f=xy(a)+Z*((hash(i,seed+1)-.5f)*1.22f+biasZ),h=xy(a+PI*.5f);
            float k=s(hash(i,seed+2)*.082f,.63f+.34f*hash(i,seed+4),t);
            float z=outq(k),life=grow(.025f+k,.17f,1);
            float l=scale*life*(.067f+.22f*hash(i,seed+11))*(1-k);
            float w=scale*life*(.008f+.042f*hash(i,seed+10));
            V q=offset+f*(scale*(.06f+(.32f+.48f*hash(i,seed+3))*z))-Y*(k*k*scale*.27f);
            lash(q,f*l,h*w,i%3==0?Ink:cold,i%3==1?White:hot,.37f);
            if(i%4==0) lash(q-h*w*1.1f,f*l*.62f,h*w*.31f,hot,White);
        }
    }
    static void sprockets(float t,int count,float radius,C c1,C c2,float forward=0,float drop=.38f,int seed=3,V start=default) {
        for(int i=0;i<count;i++){
            float a=(i+hash(i,seed)*.77f)*Tau/count;
            float k=s(hash(i,seed+2)*.18f,.64f+.36f*hash(i,seed+3),t);
            float h=radius*grow(k,.16f)*(hash(i,seed+1)*.052f+.029f);
            V p=start+(xy(a)*(.28f+.72f*hash(i,seed+4))+Z*(forward+hash(i,seed+5)-.5f))*(outq(k)*radius) - Y*(drop*k*k*radius);
            float spin=a+k*(1.6f+hash(i,seed+6)*3.1f);
            V u=xy(spin),v=xy(spin+PI/2);
            card(p,(u*Cos(k*6+i)+Z*Sin(k*6+i))*h*1.38f,v*h,i%3==1?c1:c2,7);
            if(i%3==0)sparkle(p+v*h*1.4f,h*1.8f,White,spin,.44f);
        }
    }
    class Job{
        public string id;public int ms,contact;
        public Action<float,int> draw;
        public Job(string name,int total,Action<float,int> fn,int at=0){id=name;ms=total;draw=fn;contact=at;}
    }
    static Job[] Jobs()=>new[]{
        new Job("EnemyTicket",480,Ticket,420), new Job("EnemySweep",575,Wave,500),
        new Job("Rebound",175,Back,135), new Job("Parry",285,Parry),
        new Job("Capture",355,Capture), new Job("Dodge",315,Dodge),
        new Job("Guard",245,Guard), new Job("Hit",195,(t,l)=>Impact(t,l,0)),
        new Job("HeavyHit",320,(t,l)=>Impact(t,l,1)),new Job("Break",435,(t,l)=>Impact(t,l,2)),
        new Job("Whip",315,(t,l)=>Whip(t,l,false),210), new Job("HeavyWhip",470,(t,l)=>Whip(t,l,true),315),
        new Job("Heal",680,Heal), new Job("RedCast",365,(t,l)=>Cast(t,l,0),300),
        new Job("RedMark",395,Mark),new Job("BlueCast",365,(t,l)=>Cast(t,l,1),300),
        new Job("BlueReturn",300,(t,l)=>Cast(t,l,2),235),new Job("BlueShield",575,(t,l)=>Shield(t,l,false)),
        new Job("YellowSweep",455,Leak,350),new Job("YellowHit",305,SunHit),
        new Job("EnemyWard",540,(t,l)=>Shield(t,l,true)),new Job("BossChange",970,Boss)
    };
    static Material mat;
    static void Bake(Job job) {
        var go=new GameObject(job.id);
        var anim=go.AddComponent<Animation>();
        anim.cullingType=AnimationCullingType.AlwaysAnimate;
        anim.wrapMode=WrapMode.ClampForever;
        var clip=new AnimationClip{name=job.id,legacy=true,frameRate=60,wrapMode=WrapMode.ClampForever};
        var times=new SortedSet<int>{0,job.ms};
        if(job.contact>0)times.Add(job.contact);
        int step=job.ms>550?32:job.ms>310?21:14;
        for(int i=step;i<job.ms-5;i+=step)if(job.contact==0||Abs(i-job.contact)>5)times.Add(i);
        int vertices=0,triangles=0;
        Mesh sub=null;
        for(int layer=0;layer<3;layer++){
            string title=new[]{"Body","Chips","Glint"}[layer];
            Mesh m=new Mesh{name=job.id+"_"+title};
            V[] start=null;
            Bounds box=new Bounds(V.zero,V.one*.01f);
            foreach(int ms in times) {
                b=new Plate();
                job.draw(ms/(float)(job.contact>0?job.contact:job.ms),layer);
                // Collapse in place at the gate. No line from a distant hit back to the emitter.
                if(ms==0 || ms==job.ms){
                    for(int i=0;i<b.p.Count;i+=4){
                        V c=(b.p[i]+b.p[i+1]+b.p[i+2]+b.p[i+3])*.25f;
                        for(int j=0;j<4;j++) b.p[i+j]=c;
                    }
                }
                if(ms==0){
                    if(b.p.Count==0)break;
                    start=b.p.ToArray();m.SetVertices(b.p);m.SetColors(b.colors);m.SetUVs(0,b.uv);m.SetTriangles(b.tri,0);
                    vertices+=b.p.Count;triangles+=b.tri.Count/3;
                    foreach(var p in start)box.Encapsulate(p);
                    continue;
                }
                if(b.p.Count!=start.Length)throw new Exception(job.id+" topology @ "+ms+" "+title);
                V[] delta=b.p.ToArray();
                for(int i=0;i<delta.Length;i++){
                    if(!float.IsFinite(delta[i].sqrMagnitude))throw new Exception(job.id+" invalid vertex");
                    // The final pose has zero area on each primitive.
                    box.Encapsulate(delta[i]);delta[i]-=start[i];
                }
                m.AddBlendShapeFrame("Expose",100f*ms/job.ms,delta,null,null);
            }
            if(start==null){Obj.DestroyImmediate(m);continue;}
            box.Expand(.12f);m.bounds=box;
            if(sub==null){AssetDatabase.CreateAsset(m,Root+"Plates/"+job.id+".asset");sub=m;}
            else AssetDatabase.AddObjectToAsset(m,sub);
            var child=new GameObject(title);
            child.transform.SetParent(go.transform,false);
            var r=child.AddComponent<SkinnedMeshRenderer>();
            r.sharedMesh=m;r.localBounds=box;r.updateWhenOffscreen=true;r.sharedMaterial=mat;
            r.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;r.receiveShadows=false;
            r.lightProbeUsage=UnityEngine.Rendering.LightProbeUsage.Off;r.reflectionProbeUsage=UnityEngine.Rendering.ReflectionProbeUsage.Off;
            r.skinnedMotionVectors=false;r.motionVectorGenerationMode=MotionVectorGenerationMode.ForceNoMotion;
            r.sortingOrder=layer+2;
            float d=job.ms*.001f;
            clip.SetCurve(title,typeof(SkinnedMeshRenderer),"blendShape.Expose",AnimationCurve.Linear(0,0,d,100));
            r.SetBlendShapeWeight(0,0f);
        }
        AssetDatabase.CreateAsset(clip,Root+"Clips/"+job.id+".anim");
        anim.AddClip(clip,job.id);anim.clip=clip;anim.playAutomatically=true;
        PrefabUtility.SaveAsPrefabAsset(go,Root+"Prefabs/"+job.id+".prefab");
        Obj.DestroyImmediate(go);
        Debug.Log($"BAKED {job.id}: {vertices}v {triangles}t {times.Count} samples");
    }
    public static void Build(){
        foreach(var f in new[]{"Prefabs","Clips","Plates","Print"})Directory.CreateDirectory(Root+f);
        AssetDatabase.Refresh();
        string path=Root+"Print/Emulsion.png";
        var imp=(TextureImporter)AssetImporter.GetAtPath(path);
        imp.alphaIsTransparency=true;imp.mipmapEnabled=true;imp.sRGBTexture=true;imp.filterMode=FilterMode.Trilinear;imp.anisoLevel=4;imp.wrapMode=TextureWrapMode.Clamp;imp.textureCompression=TextureImporterCompression.Uncompressed;
        imp.SaveAndReimport();
        mat=new Material(Shader.Find("Sprites/Default")){name="SilverSalt",mainTexture=AssetDatabase.LoadAssetAtPath<Texture2D>(path)};
        AssetDatabase.CreateAsset(mat,Root+"Print/SilverSalt.mat");
        foreach(var job in Jobs())Bake(job);
        AssetDatabase.SaveAssets();AssetDatabase.Refresh();
        Review();
    }
}

