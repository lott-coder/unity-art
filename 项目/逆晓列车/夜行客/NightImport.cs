// 在美术专用的隔离 Unity 2021.3.29f1 工程，批量整理已制作 FBX 的导入设置、引用和验收报告。
// 不随产品发布，不创建或生成任何模型、动作、贴图或游戏脚本。
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Text;
using UnityEngine;
using UnityEditor;
using Object = UnityEngine.Object;

public static class NightImport {
    [Serializable] public class Card { public string name,color; public float metallic,roughness; }
    [Serializable] public class Cue { public string name; public int start,end; public bool loop; }
    [Serializable] public class Show { public string actor; public Cue[] clips; public Card[] palette; }
    const string art="Assets/DawnRail/Art/Enemies/";
    const string root="Assets/Resources/DawnRail/Enemies/";
    static string folder=Path.GetFullPath(Path.Combine(Application.dataPath,"../../../exports"));
    static string[] names={"Puppet","Crow","Guard","Beast","Keeper","Stag","Ray","Conductor"};
    static Show Read(string name) => JsonUtility.FromJson<Show>(File.ReadAllText(Path.Combine(folder,name+".json")));
    static void Check(bool pass, string msg) { if(!pass) throw new Exception(msg); }
    public static void Build(){
        var shaders=Shader.Find("Standard");
        Check(shaders!=null,"Built-in Standard missing");
        Directory.CreateDirectory(art+"Materials");
        Directory.CreateDirectory(art+"Models");
        Directory.CreateDirectory(root);
        AssetDatabase.Refresh();
        var palette=new Dictionary<string,Material>();
        foreach(var card in Read("Puppet").palette) {
            var path=art+"Materials/"+card.name+".mat";
            var m=AssetDatabase.LoadAssetAtPath<Material>(path);
            if(!m){ m=new Material(shaders); AssetDatabase.CreateAsset(m,path); }
            Color color;
            Check(ColorUtility.TryParseHtmlString("#"+card.color,out color),card.name);
            m.color=color;
            m.SetFloat("_Metallic",card.metallic*.79f);
            m.SetFloat("_Glossiness",.91f-card.roughness);
            m.EnableKeyword("_EMISSION");
            m.globalIlluminationFlags=MaterialGlobalIlluminationFlags.None;
            m.SetColor("_EmissionColor",color*(card.name=="NX_Flare"?1.25f:card.name=="NX_Signal"?.95f:.24f));
            EditorUtility.SetDirty(m);palette.Add(card.name,m);
        }
        AssetDatabase.SaveAssets();
        foreach(string id in names) {
            var show=Read(id);
            var model=art+"Models/"+id+".fbx";
            File.Copy(Path.Combine(folder,id+".fbx"),model,true);
            AssetDatabase.ImportAsset(model,ImportAssetOptions.ForceSynchronousImport);
            var imp=(ModelImporter)AssetImporter.GetAtPath(model);
            Debug.Log($"NIGHT {model} {imp.defaultClipAnimations.Length} takes");
            var take=imp.defaultClipAnimations[0].takeName;
            imp.animationType=ModelImporterAnimationType.Legacy;
            imp.importAnimation=true;
            imp.importCameras=false;
            imp.importLights=false;
            imp.animationCompression=ModelImporterAnimationCompression.Off;
            imp.importNormals=ModelImporterNormals.Import;
            imp.importTangents=ModelImporterTangents.None;
            imp.optimizeGameObjects=false;
            imp.isReadable=false;
            imp.materialImportMode=ModelImporterMaterialImportMode.ImportStandard;
            imp.clipAnimations=show.clips.Select(q=>new ModelImporterClipAnimation {
                name=q.name,takeName=take,firstFrame=q.start,lastFrame=q.end,loop=false,loopTime=false,wrapMode=q.loop?WrapMode.Loop:WrapMode.ClampForever,keepOriginalPositionY=true,keepOriginalPositionXZ=true,keepOriginalOrientation=true
            }).ToArray();
            foreach(var slot in palette) imp.AddRemap(new AssetImporter.SourceAssetIdentifier(typeof(Material),slot.Key),slot.Value);
            imp.SaveAndReimport();
            var source=AssetDatabase.LoadAssetAtPath<GameObject>(model);
            var inst=(GameObject)PrefabUtility.InstantiatePrefab(source);
            var anim=inst.GetComponent<Animation>();
            if(!anim)anim=inst.AddComponent<Animation>();
            var clips=AssetDatabase.LoadAllAssetsAtPath(model).OfType<AnimationClip>().Where(a=>!a.name.StartsWith("__preview__")).ToDictionary(a=>a.name);
            foreach(var cue in show.clips) {
                if(!anim[cue.name] && clips.ContainsKey(cue.name)) anim.AddClip(clips[cue.name],cue.name);
                Check(anim[cue.name]!=null,"clip "+cue.name+" missing "+string.Join(",",clips.Keys));
            }
            anim.clip=clips["Idle"];
            anim.playAutomatically=true;
            anim.cullingType=AnimationCullingType.AlwaysAnimate;
            var skin=inst.GetComponentInChildren<SkinnedMeshRenderer>();
            Check(skin!=null && skin.sharedMesh!=null,id+" skin");
            skin.updateWhenOffscreen=true;
            Debug.Log("MATS "+id+" "+string.Join(",",skin.sharedMaterials.Select(x=>x?x.name:"NULL")));
            PrefabUtility.SaveAsPrefabAsset(inst,root+id+".prefab");
            Object.DestroyImmediate(inst);
        }
        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Validate();
        NightCamera.Shoot();
    }
    public static void Validate() {
        var log=new StringBuilder();
        var sk=new Mesh();
        int total=0;var vertices=new List<Vector3>(42000);
        foreach(var id in names){
            var show=Read(id);
            var p=Resources.Load<GameObject>("DawnRail/Enemies/"+id);
            var g=Object.Instantiate(p);
            var a=g.GetComponent<Animation>();
            var skin=g.GetComponentInChildren<SkinnedMeshRenderer>();
            Check(skin.bones.All(x=>x!=null) && skin.sharedMaterials.All(x=>x!=null && x.shader.name=="Standard" && AssetDatabase.GetAssetPath(x).EndsWith(".mat")),id+" bad bindings");
            var ts=g.GetComponentsInChildren<Transform>();
            var positions=new Dictionary<string,Vector3[]>();
            Func<Vector3[]> points=()=>ts.SelectMany(t=>new[]{t.position,t.TransformPoint(Vector3.up),t.TransformPoint(Vector3.right)}).ToArray();
            Func<Vector3[],Vector3[],float> dist=(m,n)=>m.Zip(n,(x,y)=>Vector3.Distance(x,y)).Max();
            log.AppendLine($"{id} / {skin.sharedMesh.vertexCount} vertices / {skin.bones.Length} joints / {show.clips.Length} clips / bounds {skin.bounds}");
            foreach(var q in show.clips){
                var c=a.GetClip(q.name);
                Check(c && c.legacy && Mathf.Abs(c.length-(q.end-q.start)/30f)<.003f,id+" length "+q.name+" "+c.length);
                c.SampleAnimation(g,0);
                var first=points();
                if(q.name=="Idle"){
                    var head=ts.First(t=>t.name=="Head");
                    Debug.Log($"NIGHT {id} Head={head.position:F3}, mesh {skin.bounds.size:F3}, root {g.transform.localEulerAngles} {g.transform.localScale}");
                }
                float change=0,depth=999,top=0;
                for(int j=0;j<=q.end-q.start;j++){
                    c.SampleAnimation(g,j/30f);
                    change=Mathf.Max(change,dist(first,points()));
                    skin.BakeMesh(sk);
                    sk.GetVertices(vertices);
                    Matrix4x4 world=skin.transform.localToWorldMatrix;
                    for(int k=0;k<vertices.Count;k++){
                        Vector3 point=vertices[k];
                        float yy=point.x*world.m10+point.y*world.m11+point.z*world.m12+world.m13;
                        if (yy<depth) depth=yy;
                        if (yy>top) top=yy;
                    }
                }
                Check(change>.001f && change<200 && !float.IsNaN(top),id+" static "+q.name);
                var last=points();positions[q.name]=last;
                string prev=q.name.EndsWith("Active")?q.name.Replace("Active","Windup"):q.name.EndsWith("Recovery")?q.name.Replace("Recovery","Active"):null;
                float seam=q.loop?dist(first,last):prev==null?0:dist(first,positions[prev]);
                log.AppendLine($"{q.name,-29} {c.length,5:F2}s   y {depth,7:F3} .. {top,6:F3}   delta {change:F3}   seam {seam:F6}");
                total++;
            }
            Object.DestroyImmediate(g);
            File.WriteAllText(Path.Combine(folder,"UnityCheck.txt"),log.ToString());
        }
        Object.DestroyImmediate(sk);
        Debug.Log("NIGHT VERIFIED "+total);
    }
}




public static class NightCamera {
    // Offline inspection of imported prefab assets in the art copy only
    static void Key(Color c,float power,Vector3 euler) {
        var lamp = new GameObject("Review").AddComponent<Light>();
        lamp.type=LightType.Directional;
        lamp.intensity=power*.52f;lamp.color=c;
        lamp.transform.eulerAngles=euler;
    }
    public static void Shoot(){
        if(SystemInfo.graphicsDeviceType==UnityEngine.Rendering.GraphicsDeviceType.Null)return;
        string folder=Path.GetFullPath(Path.Combine(Application.dataPath,"../../../exports/Frames"));
        Directory.CreateDirectory(folder);
        UnityEditor.SceneManagement.EditorSceneManager.NewScene(UnityEditor.SceneManagement.NewSceneSetup.EmptyScene);
        var cam=new GameObject("Review").AddComponent<Camera>();
        cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;
        cam.backgroundColor=new Color(.174f,.208f,.313f);
        RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;
        RenderSettings.ambientLight=new Color(.325f,.335f,.405f);
        Key(new Color(1,.88f,.79f),1.16f,new Vector3(36,204,0));
        Key(new Color(.54f,.65f,1),.77f,new Vector3(9,110,0));
        Key(new Color(1,.73f,.49f),1.39f,new Vector3(38,-27,0));
        const int w=1280,h=720;
        var rt=new RenderTexture(w,h,24){antiAliasing=4};rt.Create();
        var tex=new Texture2D(w,h,TextureFormat.RGB24,false);cam.targetTexture=rt;
        int frame=0;
        Action<string,float,float,float,float,string> run=(id,height,size,pitch,azimuth,sequence)=>{
            var instance=Object.Instantiate(Resources.Load<GameObject>("DawnRail/Enemies/"+id));
            var player=instance.GetComponent<Animation>();
            player.Stop();player.playAutomatically=false;
            var skin=instance.GetComponentInChildren<SkinnedMeshRenderer>();
            var review=new GameObject("Already skinned frame");
            review.transform.SetParent(skin.transform,false);
            var baked=new Mesh();
            review.AddComponent<MeshFilter>().sharedMesh=baked;
            review.AddComponent<MeshRenderer>().sharedMaterials=skin.sharedMaterials;
            skin.enabled=false;
            cam.orthographicSize=size;
            int tick=0;
            Debug.Log($"REVIEW {frame} {id}");
            foreach(var part in sequence.Split(' ')){
                var split=part.Split('/');
                var clip=player.GetClip(split[0]);
                int count=int.Parse(split[1]);
                for(int j=0;j<count;j++){
                    player.Stop();
                    var state=player[split[0]];
                    state.enabled=true;state.speed=0;state.weight=1;state.normalizedTime=(float)j/count;
                    player.Sample();
                    skin.BakeMesh(baked);
                    float angle=azimuth+16*Mathf.Sin(tick*.048f);
                    Vector3 pivot=new Vector3(0,height,0);
                    var rot=Quaternion.Euler(pitch,180+angle,0);
                    cam.transform.SetPositionAndRotation(pivot-rot*Vector3.forward*16f,rot);
                    cam.orthographicSize=size;
                    if(id=="Ray"){
                        var matrix=cam.transform.worldToLocalMatrix * review.transform.localToWorldMatrix;
                        float maxY=0;
                        foreach(var pt in baked.vertices)
                            maxY=Mathf.Max(maxY,Mathf.Abs(matrix.MultiplyPoint3x4(pt).y));
                        cam.orthographicSize=Mathf.Max(size,maxY*1.07f);
                    }
                    cam.Render();
                    RenderTexture.active=rt;
                    tex.ReadPixels(new Rect(0,0,w,h),0,0);
                    tex.Apply(false);
                    RenderTexture.active=null;
                    File.WriteAllBytes(Path.Combine(folder,frame.ToString("D4")+".jpg"),tex.EncodeToJPG(95));
                    frame++;tick++;
                }
            }
            Object.DestroyImmediate(baked);Object.DestroyImmediate(instance);
        };
        run("Puppet",1f,1.33f,13,16,"Idle/37 ScissorsWindup/15 ScissorsActive/6 ScissorsRecovery/9 Parried/22");
        run("Crow",1.61f,1.98f,19,22,"Idle/42 SonicWindup/14 SonicActive/7 SonicRecovery/9 Parried/21");
        run("Guard",1.24f,1.67f,14,15,"Idle/36 Guard/8 ShoulderWindup/14 ShoulderActive/7 ShoulderRecovery/10 SlamWindup/15 SlamActive/8 SlamRecovery/9");
        run("Beast",.84f,1.31f,12,50,"Idle/36 Move/14 Move/14 PounceWindup/13 PounceActive/9 PounceRecovery/10");
        run("Keeper",1.24f,1.69f,12,13,"Idle/38 SweepWindup/21 SweepActive/7 SweepRecovery/9 RingWindup/14 RingActive/7 RingRecovery/10");
        run("Stag",3.14f,4.18f,13,34,"Idle/38 StompWindup/18 StompActive/7 StompRecovery/9 Transition/30 P2ChargeWindup/13 P2ChargeActive/10 P2ChargeRecovery/7 P2ReturnChargeWindup/10 P2ReturnChargeActive/10 P2ReturnChargeRecovery/7");
        run("Ray",3.66f,5.53f,30,22,"Idle/38 WingWindup/14 WingActive/9 WingRecovery/7 Transition/31 P2Idle/35 P2DiveWindup/14 P2DiveActive/9 P2DiveRecovery/9 P2WindLanesWindup/17 P2WindLanesActive/7 P2WindLanesRecovery/7");
        run("Conductor",1.67f,2.24f,14,12,"Idle/36 BatonWindup/14 BatonActive/6 BatonRecovery/7 TurnWindup/20 TurnActive/6 TurnRecovery/8 Transition/31 P2Idle/36 P2LeapWindup/18 P2LeapActive/7 P2LeapRecovery/10 P2SealWindup/13 P2SealActive/8 P2SealRecovery/9 P2Parried/21");
        cam.targetTexture=null;rt.Release();Object.DestroyImmediate(rt);Object.DestroyImmediate(tex);
        Debug.Log("REVIEW END "+frame);
    }
}



