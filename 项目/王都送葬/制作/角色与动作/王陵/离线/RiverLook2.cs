string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"D:/やりたい放題/类魂游戏_clone_0/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/RiverLook2.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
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

void Equip(GameObject h,int gear,bool loan=false){
 int i=0;foreach(var g in new[]{"Greatsword","Dagger","Staff"})h.transform.Find(g).gameObject.SetActive(gear==i++);
 if(h.transform.Find("Borrowed"))h.transform.Find("Borrowed").gameObject.SetActive(loan);
}
var k=Model("Knight",Vector3.zero,35);
var f=Model("Ferryman",new Vector3(-.91f,0,0),150);
var o=Model("Oath",new Vector3(.93f,0,0),206);
Pose(f,"Idle",.1f);Pose(o,"StaffIdle",.15f);k.SetActive(false);Equip(o,2);
Shoot("Audience",new Vector3(0,1.38f,-4.16f),new Vector3(0,1.129f,0),37);
Equip(o,0,true);Pose(o,"Held",.19f);
Shoot("Usurers",new Vector3(0,1.24f,-4.48f),new Vector3(0,1.365f,0),39);
f.SetActive(false);o.SetActive(false);
void Show(GameObject h,string key,float u,int gear=0,bool loan=false,float yaw=155f,float r=3.3f,float y=1.2f){
 h.SetActive(true);h.transform.SetPositionAndRotation(Vector3.zero,Quaternion.Euler(0,yaw,0));Pose(h,key,u);
 if(h!=f)Equip(h,gear,loan);
 Shoot((h==k?"K":h==o?"O":"F")+key+(int)(100*u),new Vector3(.11f,1.42f,-r),new Vector3(0,y,0),42);
 h.SetActive(false);
}
Show(f,"Sweep",.23f,0,false,162,3.95f);
Show(f,"Sweep",.44f,0,false,116,3.95f);
Show(f,"Heavy",.46f,0,false,143,4.85f,1.65f);
Show(f,"Heavy",.67f,0,false,125,3.4f,1.06f);
Show(f,"Stumble",.42f,0,false,160,3.44f);
Show(o,"StaffArt",.36f,2,false,168,3.92f,1.39f);
Show(o,"DaggerArt",.5f,1,false,141,2.89f,.93f);
Show(o,"Follow",.41f,1,false,133,2.94f,.93f);
Show(o,"Draw",.62f,0,false,166,3.67f,1.19f);
Show(o,"Brace",.74f,0,false,177,3.2f,1.03f);
Show(o,"Borrow",.79f,0,true,177,3.6f,1.25f);
Show(o,"Crash",.32f,0,true,150,4.2f,1.38f);
Show(o,"Crash",.57f,0,false,139,3.24f,.92f);
Show(k,"Reap",.49f,0,false,54,3.4f,1.11f);
Show(k,"Stitch",.42f,1,false,68,3.12f,.96f);
Show(k,"Repulse",.51f,2,false,38,3.46f,1.15f);
var env=ModelEnv();
foreach(var li in scene.GetRootGameObjects().Select(z=>z.GetComponent<Light>()).Where(z=>z!=null)){
 li.intensity*=.32f;if(li.transform.forward.x<-.28f && li.transform.forward.z>0)li.shadows=LightShadows.Soft;
}

GameObject ModelEnv(){return (GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Procession/Resources/Procession/Environment/GraveRiver.prefab"),scene);}
env.transform.Find("City").gameObject.SetActive(false);env.transform.Find("Sea").gameObject.SetActive(false);
env.transform.Find("Wake").gameObject.SetActive(false);
env.transform.Find("Tide").localPosition=Vector3.up*4.95f;
k.SetActive(true);Equip(k,0);Pose(k,"Idle",.3f);
void Lock(GameObject h,Vector3 at,float yaw,string key,float u,int gear=0,bool loan=false){
 var rot=Quaternion.Euler(0,yaw,0);
 h.SetActive(true);h.transform.SetPositionAndRotation(at,Quaternion.Euler(0,yaw+180,0));Pose(h,key,u);if(h==o)Equip(h,gear,loan);
 k.transform.SetPositionAndRotation(at-rot*Vector3.forward*3.2f,rot);
 var pivot=k.transform.position+Vector3.up*1.48f;
 var eye=pivot-Quaternion.Euler(16,yaw,0)*Vector3.forward*5.25f;
 var gaze=Vector3.Lerp(pivot,at+Vector3.up*1.36f,.46f);
 Shoot("RiverLock"+key,eye,gaze);
 Shoot("RiverNear"+key,at+rot*new Vector3(-2.68f,1.53f,-2.9f),at+Vector3.up*1.238f,41);
 h.SetActive(false);
}
Lock(f,new Vector3(17,8,102),55,"Sweep",.238f);
Lock(f,new Vector3(17,8,102),55,"Heavy",.488f);
Lock(o,new Vector3(0,7,137),0,"StaffArt",.42f,2);
Lock(o,new Vector3(0,7,137),0,"DaggerArt",.32f,1);
Lock(o,new Vector3(0,7,137),0,"Brace",.76f);
Lock(o,new Vector3(0,7,137),0,"Crash",.322f,0,true);
}finally{RenderTexture.active=old;RenderTexture.ReleaseTemporary(target);UnityEngine.Object.DestroyImmediate(tex);UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
