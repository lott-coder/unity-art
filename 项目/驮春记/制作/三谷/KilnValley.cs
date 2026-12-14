var temp=System.IO.Path.GetTempPath()+"tcValleyBuild/";
var dir="Assets/ApricotValleys/";
var pref=dir+"Modules/";
var home="Assets/Resources/Valleys/";
if (!Application.dataPath.Contains("tcValleyBuild/ValleyAtelier/Assets") || EditorApplication.isPlayingOrWillChangePlaymode) throw new Exception("Wrong context");
void Folder(string path){
 path=path.TrimEnd('/');
 if(AssetDatabase.IsValidFolder(path))return;
 var j=path.LastIndexOf('/');var parent=path.Substring(0,j);Folder(parent);AssetDatabase.CreateFolder(parent,path.Substring(j+1));
}
Folder(pref);Folder(home);Folder(dir+"Art");Folder(dir+"Motion");Folder(dir+"Forms");
var files=System.IO.File.ReadAllLines(temp+"batch.txt");
Vector3 V(Newtonsoft.Json.Linq.JToken a)=>new Vector3((float)a[0],(float)a[1],(float)a[2]);
T Load<T>(string p) where T: UnityEngine.Object =>AssetDatabase.LoadAssetAtPath<T>(p);
T Write<T>(T val,string fn) where T:UnityEngine.Object{
 var prev=Load<T>(fn);
 if(prev==null){AssetDatabase.CreateAsset(val,fn);return val;}
 EditorUtility.CopySerialized(val,prev);EditorUtility.SetDirty(prev);UnityEngine.Object.DestroyImmediate(val);return prev;
}
Texture2D Tex(string name,bool normal=false){
 var p=dir+"Art/"+name+".png";
 if(!System.IO.File.Exists(p) || files.Contains("Paint")){
  System.IO.File.Copy(temp+name+".png",p,true);AssetDatabase.ImportAsset(p,ImportAssetOptions.ForceSynchronousImport);
  var ti=(TextureImporter)AssetImporter.GetAtPath(p);
  ti.textureType=normal?TextureImporterType.NormalMap:TextureImporterType.Default;
  ti.sRGBTexture=name!="Toolmarks" && name!="Finish";ti.mipmapEnabled=true;ti.maxTextureSize=name=="Finish"?2048:4096;
  ti.textureCompression=TextureImporterCompression.Compressed;ti.anisoLevel=5;ti.SaveAndReimport();
 }
 return Load<Texture2D>(p);
}
Material Surface(bool glass){
 var path=dir+"Art/"+(glass?"PaleIce":"SilkAndCedar")+".mat";var a=Load<Material>(path);
 if(a!=null&&!files.Contains("Paint"))return a;
 a=new Material(Shader.Find("Standard"));a.name=glass?"PaleIce":"SilkAndCedar";
 a.mainTexture=Tex("Gouache");a.SetTexture("_BumpMap",Tex("Toolmarks",true));a.EnableKeyword("_NORMALMAP");a.SetFloat("_BumpScale",.69f);
 a.SetTexture("_MetallicGlossMap",Tex("Finish"));a.EnableKeyword("_METALLICGLOSSMAP");a.SetFloat("_GlossMapScale",.82f);
 if(glass){
  a.SetOverrideTag("RenderType","Transparent");a.SetFloat("_Mode",2);a.SetInt("_SrcBlend",5);a.SetInt("_DstBlend",10);a.SetInt("_ZWrite",0);
  a.EnableKeyword("_ALPHABLEND_ON");a.renderQueue=3000;a.color=new Color(1,1,1,.25f);
 }
 return Write(a,path);
}
var mat=Surface(false);var ice=Surface(true);
Material Land(string key){
 var path=dir+"Art/"+key+".mat";var a=Load<Material>(path);
 if(a!=null && !files.Contains("Paint"))return a;
 a=new Material(Shader.Find("Standard"));a.name=key;
 a.mainTexture=Tex(key);a.SetFloat("_Glossiness",.117f);
 return Write(a,path);
}
var report=new List<string>();
foreach(var file in files){
 if(file=="Paint"||file=="") continue;
 var isMap=new[]{"Xingxibu","Fengzhengya","Dongxingtai","DistantValleys"}.Contains(file);
 var json=Newtonsoft.Json.Linq.JObject.Parse(System.IO.File.ReadAllText(temp+file+".json"));
 var raw=System.IO.File.ReadAllBytes(temp+file+".dat");
 var folder=dir+"Forms/"+file+"/";Folder(folder);
 var root=new GameObject(file);var objs=new Dictionary<string,GameObject>();objs[""]=root;
 try {
 foreach(var pair in (Newtonsoft.Json.Linq.JObject)json["nodes"]){
  string path=pair.Key;var v=pair.Value;var pos=V(v[0]);float yaw=(float)v[1];string type=(string)v[3];string module=(string)v[4];
  var idx=path.LastIndexOf('/');var name=path.Substring(idx+1);
  var parent=objs[idx<0?"":path.Substring(0,idx)].transform;
  var ob=module==""?new GameObject(name):(GameObject)PrefabUtility.InstantiatePrefab(Load<GameObject>(pref+module+".prefab"));
  ob.name=name;ob.transform.SetParent(parent,false);ob.transform.localPosition=pos;ob.transform.localRotation=Quaternion.Euler(0,yaw*Mathf.Rad2Deg,0);
  ob.transform.localScale=Vector3.one*(type.StartsWith("scale")?float.Parse(type.Substring(5),System.Globalization.CultureInfo.InvariantCulture):1f);
  ob.SetActive((bool)v[2]);objs[path]=ob;
  if(module!=""){PrefabUtility.RecordPrefabInstancePropertyModifications(ob.transform);PrefabUtility.RecordPrefabInstancePropertyModifications(ob);}
  var data=json["meshes"][path];if(data==null)continue;
  int off=(int)data[0],nv=(int)data[1],nt=(int)data[2];
  var m=new Mesh();m.name=path.Replace("/","_");
  if(nv>=65535)m.indexFormat=UnityEngine.Rendering.IndexFormat.UInt32;
  var pts=new Vector3[nv];var normals=new Vector3[nv];var uv=new Vector2[nv];var tri=new int[nt];var buf=new float[nv*8];
  Buffer.BlockCopy(raw,off,buf,0,nv*32);Buffer.BlockCopy(raw,off+nv*32,tri,0,nt*4);
  for(int i=0,j=0;i<nv;i++,j+=8){
   pts[i]=new Vector3(buf[j],buf[j+1],buf[j+2]);normals[i]=new Vector3(buf[j+3],buf[j+4],buf[j+5]);
   if(normals[i].sqrMagnitude<.01f)normals[i]=Vector3.up;
   uv[i]=new Vector2(buf[j+6],buf[j+7]);
  }
  m.vertices=pts;m.normals=normals;m.uv=uv;m.triangles=tri;m.RecalculateTangents();m.RecalculateBounds();
  m=Write(m,folder+m.name+".asset");
  if(type!="collider"){
   ob.AddComponent<MeshFilter>().sharedMesh=m;var mr=ob.AddComponent<MeshRenderer>();
   mr.sharedMaterial=type=="floor"?Land(file+(name.StartsWith("Return")?"Spur":"Path")):name=="Crystal"?ice:mat;
   if(path.StartsWith("Vista/")||path.Contains("Wisp")||name=="Crystal")mr.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
  }
  if(type=="collider"||type=="floor"){ob.AddComponent<MeshCollider>().sharedMesh=m;}
 }
 foreach(var hit in json["hits"]){
  var bc=objs[(string)hit[0]].AddComponent<BoxCollider>();bc.center=V(hit[1]);bc.size=V(hit[2]);
 }
 if(file=="Watermill"){
  var wh=objs["Rotor"];var still=UnityEngine.Object.Instantiate(wh,objs["Frozen"].transform,false);still.name="Rotor";
  wh.transform.SetParent(objs["Thawed"].transform,false);
 }
 foreach(var pair in (Newtonsoft.Json.Linq.JObject)json["clips"]){
  var v=pair.Value;string path=(string)v[0];var ob=objs[path];var axis=(string)v[1];float duration=(float)v[2],amp=(float)v[3];
  var clip=new AnimationClip();clip.name=file+"_"+pair.Key;clip.legacy=true;clip.wrapMode=WrapMode.Loop;clip.frameRate=30;
  bool rotate=axis=="spin" || axis=="turn" || axis=="sway";
  for(int l=0;l<(rotate?4:1);l++){
   var curve=new AnimationCurve();int index=axis=="x"?0:axis=="y"?1:2;
   for(int j=0;j<=48;j++){
    float u=j/48f;float a=2*Mathf.PI*u;
    float value=rotate?(ob.transform.localRotation*Quaternion.AngleAxis(axis=="sway"?Mathf.Sin(a)*amp:amp*u,axis=="turn"?Vector3.up:Vector3.forward))[l]:ob.transform.localPosition[index]+Mathf.Sin(a)*amp;
    curve.AddKey(u*duration,value);
   }
   for(int key=0;key<=48;key++)curve.SmoothTangents(key,0);
   clip.SetCurve("",typeof(Transform),rotate?"localRotation."+"xyzw"[l]:"localPosition."+axis,curve);
  }
  if(rotate)clip.EnsureQuaternionContinuity();clip=Write(clip,dir+"Motion/"+clip.name+".anim");
  var a1=ob.AddComponent<Animation>();a1.AddClip(clip,clip.name);a1.clip=clip;a1.playAutomatically=true;a1.wrapMode=WrapMode.Loop;a1.cullingType=AnimationCullingType.AlwaysAnimate;
 }
 string output=(isMap?home:pref)+file+".prefab";
 var saved=PrefabUtility.SaveAsPrefabAsset(root,output);
 if(saved==null)throw new Exception("No output "+output);
 report.Add(file+" "+saved.GetComponentsInChildren<MeshFilter>(true).Length+" meshes");
 } finally { UnityEngine.Object.DestroyImmediate(root); }
}
AssetDatabase.SaveAssets();
return report;

