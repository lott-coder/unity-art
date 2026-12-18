// Offline Unity 2021.3 press. Keep in an isolated art copy, never in the game.
// Reads hand-drawn png layers and frame positions from layers.json next to Assets.
using System;
using System.IO;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using UObject = UnityEngine.Object;
public static class StagePress
{
    [Serializable] public class Layer {public string name; public float px,py,ppu; public int sort;}
    [Serializable] public class Scene {public string n,anim; public float seconds; public int cols,w,h,cells; public Layer[] layers;}
    [Serializable] public class Plan {public Scene[] stages;}
    const string Root="Assets/Resources/Backbeat/Stages/";
    static string[] Labels={"Sky","Streetwall","Ground","Rim","WingL","Ambient","WingR"};
    static string Save=>Environment.GetEnvironmentVariable("BB_STAGE_PREVIEW");
    static void Require(bool test,string error) {if(!test) throw new Exception(error);}
    static string FileFor(Layer l)=>Root+"Art/"+l.name+".png";
    static Sprite[] Sheet(Layer l)=>AssetDatabase.LoadAllAssetsAtPath(FileFor(l)).OfType<Sprite>().OrderBy(s=>s.name).ToArray();
    static void Import(Scene row,int index) {
        var l=row.layers[index];
        var t=(TextureImporter)AssetImporter.GetAtPath(FileFor(l));
        t.textureType=TextureImporterType.Sprite;
        t.spriteImportMode=index==5 ? SpriteImportMode.Multiple:SpriteImportMode.Single;
        t.spritePixelsPerUnit=l.ppu;
        t.alphaIsTransparency=true;
        t.isReadable=false;
        t.sRGBTexture=true;
        t.npotScale=TextureImporterNPOTScale.None;
        t.maxTextureSize=2048;
        t.wrapMode=TextureWrapMode.Clamp;
        t.filterMode=FilterMode.Bilinear;
        t.textureCompression=TextureImporterCompression.Uncompressed;
        t.mipmapEnabled=false;
        TextureImporterSettings opts=new TextureImporterSettings();
        t.ReadTextureSettings(opts);
        opts.spriteMeshType=SpriteMeshType.FullRect;
        opts.spriteGenerateFallbackPhysicsShape=false;
        t.SetTextureSettings(opts);
        if(index==5) {
            int rows=(row.cells+row.cols-1)/row.cols;
            t.spritesheet=Enumerable.Range(0,row.cells).Select(i=>new SpriteMetaData{
                name=l.name+"_"+i.ToString("D2"),alignment=0,pivot=new Vector2(.5f,.5f),
                rect=new Rect(2+(i%row.cols)*(row.w+4),2+(rows-i/row.cols-1)*(row.h+4),row.w,row.h)
            }).ToArray();
        }
        t.SaveAndReimport();
    }
    static RuntimeAnimatorController MakeCycle(Scene row, Sprite[] frames) {
        var prefix=Root+"Motion/"+row.n+"_"+row.anim;
        var clip=AssetDatabase.LoadAssetAtPath<AnimationClip>(prefix+".anim");
        if(!clip){clip=new AnimationClip();AssetDatabase.CreateAsset(clip,prefix+".anim");}
        clip.frameRate=120;
        var binding=EditorCurveBinding.PPtrCurve("",typeof(SpriteRenderer),"m_Sprite");
        var keys=new ObjectReferenceKeyframe[row.cells+1];
        for(int i=0;i<=row.cells;i++) keys[i]=new ObjectReferenceKeyframe{
            time=i==row.cells?row.seconds-1f/120:i*row.seconds/row.cells, value=frames[Math.Min(i,row.cells-1)]};
        AnimationUtility.SetObjectReferenceCurve(clip,binding,keys);
        var props=AnimationUtility.GetAnimationClipSettings(clip);
        props.loopTime=true;props.stopTime=row.seconds;
        AnimationUtility.SetAnimationClipSettings(clip,props);
        EditorUtility.SetDirty(clip);
        var control=AssetDatabase.LoadAssetAtPath<AnimatorController>(prefix+".controller");
        if(!control){
            control=AnimatorController.CreateAnimatorControllerAtPath(prefix+".controller");
            var machine=control.layers[0].stateMachine;
            var state=machine.AddState(row.anim);
            machine.defaultState=state;
            state.motion=clip;
            state.writeDefaultValues=false;
        }
        return control;
    }
    static void Assemble(Scene row) {
        for(int i=0;i<6;i++) if(i!=4||row.n=="Street") Import(row,i);
        var root=new GameObject(row.n);
        for(int i=0;i<7;i++) {
            var layer=row.layers[i==6?4:i];
            var frames=Sheet(layer);
            Require(frames.Length==(i==5?row.cells:1),"Missing frames "+layer.name+" "+frames.Length);
            var child=new GameObject(Labels[i]); child.transform.SetParent(root.transform,false);
            child.transform.localPosition=new Vector3((layer.px-960)*(i==6?-1:1)/108,(540-layer.py)/108,0);
            var sr=child.AddComponent<SpriteRenderer>();
            sr.flipX=i==6;sr.sortingOrder=layer.sort;sr.sprite=frames[0];
            if(i==5)child.AddComponent<Animator>().runtimeAnimatorController=MakeCycle(row,frames);
        }
        PrefabUtility.SaveAsPrefabAsset(root,Root+row.n+".prefab",out bool success);
        Require(success,"save "+row.n);
        UObject.DestroyImmediate(root);
    }
    public static void AssembleAll() {
        Require(File.ReadAllText("scene_owner.txt").Trim()=="bb70d8_20261216","offline press only");
        var plan=JsonUtility.FromJson<Plan>(File.ReadAllText("layers.json"));
        foreach(var r in plan.stages)Assemble(r);
        AssetDatabase.SaveAssets();AssetDatabase.Refresh();
        Verify();
    }
    static void Capture(Camera cam,int w,int h,string file,float x=0,float y=0) {
        if(SystemInfo.graphicsDeviceType==UnityEngine.Rendering.GraphicsDeviceType.Null)return;
        cam.orthographic=true;cam.transform.position=new Vector3(x,y,-10);
        cam.orthographicSize=5*Mathf.Max(1,16f/9*h/w);
        cam.aspect=(float)w/h;
        cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=Color.green;
        var target=RenderTexture.GetTemporary(w,h,24,RenderTextureFormat.ARGB32);
        var old=RenderTexture.active;
        cam.targetTexture=target;cam.Render();
        RenderTexture.active=target;
        var photo=new Texture2D(w,h,TextureFormat.RGB24,false);
        photo.ReadPixels(new Rect(0,0,w,h),0,0);photo.Apply();
        File.WriteAllBytes(Path.Combine(Save,file+".png"),photo.EncodeToPNG());
        Require(!photo.GetPixels32().Any(px=>px.g>230&&px.r<15&&px.b<15),"green hole "+file);
        RenderTexture.active=old;cam.targetTexture=null;RenderTexture.ReleaseTemporary(target);
        UObject.DestroyImmediate(photo);
    }
    public static void Verify() {
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        var cam=new GameObject("ReviewCam").AddComponent<Camera>();
        var log=new StringBuilder("Unity "+Application.unityVersion+" | "+SystemInfo.graphicsDeviceType+" | "+SystemInfo.graphicsDeviceName+"\n");
        var plan=JsonUtility.FromJson<Plan>(File.ReadAllText("layers.json"));
        foreach(var row in plan.stages) {
            var model=Resources.Load<GameObject>("Backbeat/Stages/"+row.n);
            Require(model,"Resource "+row.n);
            var go=UObject.Instantiate(model);
            var rs=go.GetComponentsInChildren<SpriteRenderer>();
            Require(rs.Length==7&&rs.All(r=>r.sprite&&r.sharedMaterial&&r.sortingOrder<=-150),"Renderer "+row.n);
            var animator=go.GetComponentInChildren<Animator>();
            var clip=animator.runtimeAnimatorController.animationClips.Single();
            var sprites=Sheet(row.layers[5]);
            Require(clip.isLooping&&Math.Abs(clip.length-row.seconds)<.0001f,"Loop "+row.n+" "+clip.length);
            var render=animator.GetComponent<SpriteRenderer>();
            for(int k=0;k<=row.cells*2;k++) {
                clip.SampleAnimation(animator.gameObject,((k%row.cells)+.32f)*row.seconds/row.cells);
                Require(render.sprite==sprites[k%row.cells],"Frame "+row.n+" "+k);
            }
            animator.Rebind();
            animator.Update(0);
            for(int k=0;k<=row.cells*2;k++) {
                animator.Update((k==0?.5f:1f)*row.seconds/row.cells);
                Require(render.sprite==sprites[k%row.cells],"Animator "+row.n+" "+k+" "+render.sprite.name);
            }
            animator.speed=0; animator.Update(.75f);
            Require(render.sprite==sprites[0],"Paused "+row.n);
            animator.speed=1;animator.Update(row.seconds/row.cells);
            Require(render.sprite==sprites[1],"Resume "+row.n);
            clip.SampleAnimation(animator.gameObject,0);
            var initial=rs.Select(r=>r.transform.localPosition).ToArray();
            Action<float> pan = u=>{
                for(int i=0;i<rs.Length;i++){
                    string n=rs[i].name;
                    float dx=n=="Sky"?.3f*u:n=="Ground"?0:n=="Rim"?-.48f*u:n=="WingL"?.28f-.28f*u:n=="WingR"?-.28f-.28f*u:.13f*u;
                    rs[i].transform.localPosition=initial[i]+Vector3.right*dx;
                }
            };
            pan(0);
            Capture(cam,1920,1080,row.n);
            pan(1);
            clip.SampleAnimation(animator.gameObject,row.seconds*.53f);
            Capture(cam,1680,720,row.n+"-wide",.105f,-.063f);
            Capture(cam,960,720,row.n+"-narrow",-.105f,.063f);
            pan(-1);
            Capture(cam,1680,720,row.n+"-wideL",-.105f,.063f);
            Capture(cam,960,720,row.n+"-narrowL",.105f,-.063f);
            var textures=rs.Select(r=>r.sprite.texture).Distinct();
            log.AppendLine(row.n+" | "+rs.Length+" sprites | "+row.cells+" cels x 2 cycles (clip + Animator, pause + resume) | "+clip.length+" s | "+textures.Sum(t=>t.width*t.height*4)+" bytes RGBA | 16:9 center, 21:9 and 4:3 pan +/-1 with shake");
            UObject.DestroyImmediate(go);
        }
        File.WriteAllText(Path.Combine(Save,"StageCheck.txt"),log.ToString());
        Debug.Log("StagePress success "+log);
    }
}


