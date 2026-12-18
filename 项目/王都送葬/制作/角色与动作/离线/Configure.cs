string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/RoleAtelier_01a279af/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/Configure.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
foreach(var key in new[]{"Livery","Chisel","MetalGloss"}){
 var tex=(TextureImporter)AssetImporter.GetAtPath(dir+key+".png");
 tex.textureType=key=="Chisel"?TextureImporterType.NormalMap:TextureImporterType.Default;
 tex.sRGBTexture=key=="Livery";tex.maxTextureSize=4096;tex.mipmapEnabled=true;tex.anisoLevel=4;
 tex.textureCompression=TextureImporterCompression.Compressed;tex.alphaIsTransparency=false;
 tex.SaveAndReimport();System.IO.File.AppendAllText(status,key+"\n");
}
var mat=AssetDatabase.LoadAssetAtPath<Material>(dir+"Processional.mat");
if (!mat){mat=new Material(Shader.Find("Standard"));AssetDatabase.CreateAsset(mat,dir+"Processional.mat");}
mat.SetTexture("_MainTex",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"Livery.png"));
mat.SetTexture("_MetallicGlossMap",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"MetalGloss.png"));
mat.SetTexture("_BumpMap",AssetDatabase.LoadAssetAtPath<Texture2D>(dir+"Chisel.png"));
mat.SetFloat("_BumpScale",.62f);mat.SetFloat("_GlossMapScale",.92f);
mat.EnableKeyword("_METALLICGLOSSMAP");mat.EnableKeyword("_NORMALMAP");EditorUtility.SetDirty(mat);AssetDatabase.SaveAssetIfDirty(mat);
foreach(string role in new[]{"Knight","Keeper","Guard","Odo"}){
 string src=dir+role+".fbx";var imp=(ModelImporter)AssetImporter.GetAtPath(src);
 imp.animationType=ModelImporterAnimationType.Legacy;imp.importAnimation=true;
 imp.animationCompression=ModelImporterAnimationCompression.KeyframeReduction;
 imp.animationPositionError=.05f;imp.animationRotationError=.15f;imp.animationScaleError=.08f;
 imp.materialImportMode=ModelImporterMaterialImportMode.None;imp.importCameras=false;imp.importLights=false;
 imp.importNormals=ModelImporterNormals.Import;imp.importTangents=ModelImporterTangents.CalculateMikk;
 string text=System.IO.File.ReadAllText(@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/"+role+".json");var arr=Newtonsoft.Json.Linq.JObject.Parse(text)["clips"];
 imp.clipAnimations=arr.Select(c=>new ModelImporterClipAnimation{name=(string)c["name"],takeName="Scene",firstFrame=(float)c["first"],lastFrame=(float)c["last"],loopTime=(bool)c["loop"],wrapMode=(bool)c["loop"]?WrapMode.Loop:WrapMode.ClampForever}).ToArray();
 imp.SaveAndReimport();
 System.IO.File.AppendAllText(status,role+" "+AssetDatabase.LoadAllAssetsAtPath(src).OfType<AnimationClip>().Count()+"\n");
}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
