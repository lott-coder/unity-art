string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/RiverAtelier_01a279af/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/BindRiver.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
AssetDatabase.Refresh(ImportAssetOptions.ForceSynchronousImport);
var mat=AssetDatabase.LoadAssetAtPath<Material>(dir+"Processional.mat");
var lit=AssetDatabase.LoadAssetAtPath<Material>(dir+"SunDebt.mat");
if (!lit){lit=new Material(mat);lit.name="SunDebt";lit.EnableKeyword("_EMISSION");lit.SetColor("_EmissionColor",new Color(.87f,.36f,.066f));lit.globalIlluminationFlags=MaterialGlobalIlluminationFlags.None;AssetDatabase.CreateAsset(lit,dir+"SunDebt.mat");}
foreach(string role in new[]{"Knight","Ferryman","Oath"}){
 string src=dir+role+".fbx";var imp=(ModelImporter)AssetImporter.GetAtPath(src);
 imp.animationType=ModelImporterAnimationType.Legacy;imp.importAnimation=true;
 imp.animationCompression=ModelImporterAnimationCompression.KeyframeReduction;
 imp.animationPositionError=.015f;imp.animationRotationError=.035f;imp.animationScaleError=.06f;
 imp.materialImportMode=ModelImporterMaterialImportMode.None;imp.importCameras=false;imp.importLights=false;
 imp.importNormals=ModelImporterNormals.Import;imp.importTangents=ModelImporterTangents.CalculateMikk;
 string text=System.IO.File.ReadAllText(@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/"+role+".json");var arr=Newtonsoft.Json.Linq.JObject.Parse(text)["clips"];
 imp.clipAnimations=arr.Select(c=>new ModelImporterClipAnimation{name=(string)c["name"],takeName="Scene",firstFrame=(float)c["first"],lastFrame=(float)c["last"],loopTime=(bool)c["loop"],wrapMode=(bool)c["loop"]?WrapMode.Loop:WrapMode.ClampForever}).ToArray();
 imp.SaveAndReimport();
 var root=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(src));root.name=role;
 try {
 var anim=root.GetComponent<Animation>();anim.playAutomatically=false;anim.cullingType=AnimationCullingType.AlwaysAnimate;
 var clips=AssetDatabase.LoadAllAssetsAtPath(src).OfType<AnimationClip>().Where(x=>!x.name.StartsWith("__")).ToArray();
 anim.clip=clips.First(x=>x.name==(role=="Oath"?"StaffIdle":"Idle"));anim.clip.SampleAnimation(root,0f);
 var grip=root.GetComponentsInChildren<Transform>().First(t=>t.name=="Grip");
 foreach(var skin in root.GetComponentsInChildren<SkinnedMeshRenderer>(true)){
  string n=skin.name;
  skin.sharedMaterial=n=="Borrowed"?lit:mat;skin.localBounds=new Bounds(Vector3.zero,Vector3.one*7f);
  skin.updateWhenOffscreen=false;skin.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.On;skin.receiveShadows=true;
  if (n!="Regalia" && n!="Flask" && n!="Borrowed"){
   var m=new Mesh();skin.BakeMesh(m);
   var end=m.vertices.Select(v=>skin.transform.TransformPoint(v)).OrderByDescending(v=>(v-grip.position).sqrMagnitude).First();
   var tr=new GameObject(n+"Tip").transform;tr.SetParent(grip,false);tr.position=end;
   UnityEngine.Object.DestroyImmediate(m);
  }
  if(n!="Regalia")skin.gameObject.SetActive(n==(role=="Knight"?"Greatsword":role=="Oath"?"Staff":"Oar"));
 }
 var asset=PrefabUtility.SaveAsPrefabAsset(root,dest+role+".prefab",out bool ok);
 System.IO.File.AppendAllText(status,role+" "+ok+" T "+anim.GetClipCount()+"\n");
 }finally{UnityEngine.Object.DestroyImmediate(root);}
}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
