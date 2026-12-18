string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/RiverAtelier_01a279af/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/Prior.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
var target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
var old=RenderTexture.active;
var tex=new Texture2D(1280,720,TextureFormat.RGB24,false);
try {
GameObject Spawn(string n){var go=new GameObject(n);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(go,scene);return go;}
GameObject Model(string n,Vector3 pos,float turn){
 var go=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(dest+n+".prefab"),scene);
 go.transform.SetPositionAndRotation(pos,Quaternion.Euler(0,turn,0));
 return go;
}
void LightAt(Vector3 pos,Color color,float power){
 var l=Spawn("studio").AddComponent<Light>();l.type=LightType.Directional;l.color=color;l.intensity=power;l.transform.rotation=Quaternion.LookRotation(-pos);
}
LightAt(new Vector3(3,4,-2),new Color(1,.8f,.61f),1.09f);
LightAt(new Vector3(-4,2,-1),new Color(.5f,.67f,.93f),.86f);
LightAt(new Vector3(1,3,4),new Color(1,.89f,.74f),1.15f);
var cam=Spawn("review").AddComponent<Camera>();cam.scene=scene;cam.fieldOfView=59;cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.backgroundColor=new Color(.247f,.271f,.323f);cam.clearFlags=CameraClearFlags.SolidColor;cam.targetTexture=target;cam.enabled=false;
void Shoot(string name,Vector3 eye,Vector3 focus,float fov=59f){
 cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(focus-eye));cam.fieldOfView=fov;
 var dup=new List<GameObject>();
 foreach(var o in scene.GetRootGameObjects()){
 if(!o.activeSelf||!o.GetComponent<Animation>())continue;var fresh=UnityEngine.Object.Instantiate(o);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(fresh,scene);o.SetActive(false);dup.Add(o);dup.Add(fresh);
 }
 cam.Render();
 for(int i=0;i<dup.Count;i+=2){UnityEngine.Object.DestroyImmediate(dup[i+1]);dup[i].SetActive(true);}RenderTexture.active=target;tex.ReadPixels(new Rect(0,0,1280,720),0,0);tex.Apply();
 System.IO.File.WriteAllBytes(@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/"+name+".png",tex.EncodeToPNG());
}
void Pose(GameObject go,string n,float u){
 var a=go.GetComponent<Animation>().GetClip(n);
 a.SampleAnimation(go,u*a.length);
 foreach(var s in go.GetComponentsInChildren<SkinnedMeshRenderer>())s.updateWhenOffscreen=true;
}
var k=Model("Knight",Vector3.zero,0);
foreach(var act in new[]{"TurnR","Roll","Run","Heavy"}){
 float t=act=="TurnR"?.32f:act=="Roll"?.428f:act=="Run"?.31f:.377f;Pose(k,act,t);
 Shoot("old-"+act,act=="TurnR"?new Vector3(.67f,1.88f,-1.4f):new Vector3(-2.09f,1.47f,-1.65f),new Vector3(0,act=="TurnR"?1.31f:.95f,0),act=="TurnR"?42:45);
}
}finally{RenderTexture.active=old;RenderTexture.ReleaseTemporary(target);UnityEngine.Object.DestroyImmediate(tex);UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
