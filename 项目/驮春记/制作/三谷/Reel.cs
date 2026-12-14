var temp=System.IO.Path.GetTempPath()+"tcValleyBuild/";
var path=temp+"Reel/";
EditorApplication.delayCall+=()=>{ try{var report=new List<string>();
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
var camObj=new GameObject("ProofLens");UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(camObj,scene);
var cam=camObj.AddComponent<Camera>();cam.enabled=false;cam.scene=scene;cam.nearClipPlane=.075f;cam.farClipPlane=320;
cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.81f,.898f,.96f);
var lamp=new GameObject("Key");UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(lamp,scene);
var key=lamp.AddComponent<Light>();key.type=LightType.Directional;key.intensity=1.07f;key.color=new Color(1f,.935f,.837f);key.shadows=LightShadows.Soft;key.shadowStrength=.7f;key.shadowBias=.03f;key.shadowNormalBias=.27f;lamp.transform.rotation=Quaternion.Euler(49,-34,0);
var fillObj=new GameObject("Skylight");UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(fillObj,scene);
var fill=fillObj.AddComponent<Light>();fill.type=LightType.Directional;fill.color=new Color(.7f,.838f,1f);fill.intensity=.54f;fillObj.transform.rotation=Quaternion.Euler(38,149,0);
var oldRT=RenderTexture.active;
var rt=RenderTexture.GetTemporary(960,540,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
var shot=new Texture2D(960,540,TextureFormat.RGB24,false);
Vector3 V(Newtonsoft.Json.Linq.JToken a)=>new Vector3((float)a[0],(float)a[1],(float)a[2]);
try{
cam.targetTexture=rt;
foreach(string line in new[]{"Xingxibu +","Fengzhengya +","Dongxingtai +"}){
 var args1=line.Split(' ');var file=args1[0];if(file.Length==0)continue;
 string asset=(new[]{"Xingxibu","Fengzhengya","Dongxingtai","DistantValleys"}.Contains(file)?"Assets/Resources/Valleys/":"Assets/ApricotValleys/Modules/")+file+".prefab";
 var pref=AssetDatabase.LoadAssetAtPath<GameObject>(asset);if(!pref)throw new Exception("Missing "+asset);
 var instance=(GameObject)PrefabUtility.InstantiatePrefab(pref,scene);
 var data=Newtonsoft.Json.Linq.JObject.Parse(System.IO.File.ReadAllText(temp+file+".json"));

 bool spring=args1.Contains("+");bool opened=args1.Contains("open")||spring;
 var anchor=instance.transform.Find("Anchors/Token");
 if(anchor!=null){
  var type=file=="Xingxibu"?"ChippedBowl":file=="Fengzhengya"?"SwallowKite":"BrassAstrolabe";
  var token=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Resources/SpringCast/"+type+".prefab"),scene);
  token.transform.SetParent(anchor,false);token.transform.localPosition=Vector3.zero;token.transform.localRotation=Quaternion.Euler(0,file=="Fengzhengya"?90:-90,0);
  var size=token.GetComponentInChildren<Renderer>().bounds.size.magnitude; token.transform.localScale*=(file=="Xingxibu"?.72f:.88f)/size;token.transform.localPosition+=Vector3.up*.77f;report.Add(type+" bounds="+token.GetComponentInChildren<Renderer>().bounds.size);
 }
 foreach(var tr in instance.GetComponentsInChildren<Transform>(true)){
  var n=tr.name;
  if(n=="Winter"||n=="Frozen"||n=="WinterRill")tr.gameObject.SetActive(!spring);
  if(n=="Spring"||n=="Thawed"||n=="SpringFont"||n=="SpringRill")tr.gameObject.SetActive(spring);
  if(n=="SideRoot"||n=="MainRoot")tr.gameObject.SetActive(!opened);
  if(n=="SideBridge"||n=="MainBridge")tr.gameObject.SetActive(opened);
 }
 if(spring)foreach(var a in instance.GetComponentsInChildren<Animation>())a.clip.SampleAnimation(a.gameObject,1.7f);
 int count=0;
 foreach(var row in Newtonsoft.Json.Linq.JArray.Parse(System.IO.File.ReadAllText(path+file+".json"))){
  var id=(string)row[0];
  foreach(var motion in instance.GetComponentsInChildren<Animation>())motion.clip.SampleAnimation(motion.gameObject,(float)row[4]%motion.clip.length);
  var pos=V(row[1]);cam.transform.position=pos;cam.transform.LookAt(V(row[2]));cam.orthographic=(float)row[3]<0;
  if(cam.orthographic)cam.orthographicSize=-(float)row[3];else cam.fieldOfView=(float)row[3];
  cam.Render();RenderTexture.active=rt;shot.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);shot.Apply();
  System.IO.File.WriteAllBytes(path+id+".jpg",shot.EncodeToJPG(94));count++;
 }
 report.Add(file+" "+count);UnityEngine.Object.DestroyImmediate(instance);
}
}finally{
 cam.targetTexture=null;RenderTexture.active=oldRT;RenderTexture.ReleaseTemporary(rt);UnityEngine.Object.DestroyImmediate(shot);
 UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);
}
System.IO.File.WriteAllLines(path+"done.txt",report);} catch(Exception ex){ System.IO.File.WriteAllText(path+"failed.txt",ex.ToString());} };return "Capture queued";

