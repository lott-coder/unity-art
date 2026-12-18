string dir="Assets/Procession/Art/Processionals/",dest="Assets/Procession/Resources/Characters/";
if(Application.dataPath!=@"D:/やりたい放題/类魂游戏_clone_0/Assets" || EditorApplication.isPlaying) throw new Exception("unexpected editor");
string status=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/RiverFilm2.log";System.IO.File.WriteAllText(status,"start");EditorApplication.delayCall+=()=>{try{
var scene=UnityEditor.SceneManagement.EditorSceneManager.NewPreviewScene();
string frames=@"C:/Users/Administrator/AppData/Local/CodexBlenderMCP/sessions/01a279af-9d3c-7952-92bb-649e047d65dd/exports/riverfilm2";System.IO.Directory.CreateDirectory(frames);
var target=RenderTexture.GetTemporary(1280,720,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
var old=RenderTexture.active;
var tex=new Texture2D(1280,720,TextureFormat.RGB24,false);
try {
GameObject Spawn(string n){var go=new GameObject(n);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(go,scene);return go;}
GameObject Model(string n,Vector3 pos,float turn){
 var go=(GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>(dest+n+".prefab"),scene);
 foreach(var v in go.GetComponentsInChildren<Renderer>(true))v.gameObject.layer=8;
 go.transform.SetPositionAndRotation(pos,Quaternion.Euler(0,turn,0));
 return go;
}
void LightAt(Vector3 pos,Color color,float power){
 var l=Spawn("studio").AddComponent<Light>();l.type=LightType.Directional;l.color=color;l.intensity=power;l.transform.rotation=Quaternion.LookRotation(-pos);
}
LightAt(new Vector3(3,4,-2),new Color(1,.8f,.61f),1.09f);
LightAt(new Vector3(-4,2,-1),new Color(.5f,.67f,.93f),.86f);
LightAt(new Vector3(1,3,4),new Color(1,.89f,.74f),1.15f);
var cam=Spawn("review").AddComponent<Camera>();cam.scene=scene;cam.fieldOfView=59;cam.nearClipPlane=.085f;cam.farClipPlane=240;cam.backgroundColor=new Color(.135f,.153f,.189f);cam.clearFlags=CameraClearFlags.SolidColor;cam.targetTexture=target;cam.enabled=false;
void Shoot(string name,Vector3 eye,Vector3 focus,float fov=59f){
 cam.transform.SetPositionAndRotation(eye,Quaternion.LookRotation(focus-eye));cam.fieldOfView=fov;
 var dup=new List<GameObject>();
 foreach(var o in scene.GetRootGameObjects()){
 if(!o.activeSelf||!o.GetComponent<Animation>())continue;var fresh=UnityEngine.Object.Instantiate(o);UnityEngine.SceneManagement.SceneManager.MoveGameObjectToScene(fresh,scene);o.SetActive(false);dup.Add(o);dup.Add(fresh);
 }
 cam.Render();
 for(int i=0;i<dup.Count;i+=2){UnityEngine.Object.DestroyImmediate(dup[i+1]);dup[i].SetActive(true);}RenderTexture.active=target;tex.ReadPixels(new Rect(0,0,1280,720),0,0);tex.Apply();
 System.IO.File.WriteAllBytes(frames+"/"+name+".jpg",tex.EncodeToJPG(95));
}
void Pose(GameObject go,string n,float u){
 var a=go.GetComponent<Animation>().GetClip(n);
 a.SampleAnimation(go,u*a.length);
 foreach(var s in go.GetComponentsInChildren<SkinnedMeshRenderer>())s.updateWhenOffscreen=true;
}

var env=ModelEnv();
foreach(var li in scene.GetRootGameObjects().Select(z=>z.GetComponent<Light>()).Where(z=>z!=null)){
 li.intensity*=.32f;if(li.transform.forward.x<-.28f && li.transform.forward.z>0)li.shadows=LightShadows.Soft;
}

GameObject ModelEnv(){return (GameObject)PrefabUtility.InstantiatePrefab(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Procession/Resources/Procession/Environment/GraveRiver.prefab"),scene);}
env.transform.Find("City").gameObject.SetActive(false);env.transform.Find("Sea").gameObject.SetActive(false);
env.transform.Find("Wake").gameObject.SetActive(false);
env.transform.Find("Tide").localPosition=Vector3.up*4.95f;
void Equip(GameObject h,int gear,bool loan=false){
 int i=0;foreach(var g in new[]{"Greatsword","Dagger","Staff"})h.transform.Find(g).gameObject.SetActive(gear==i++);
 if(h.transform.Find("Borrowed"))h.transform.Find("Borrowed").gameObject.SetActive(loan);
}

void PortraitLight(Vector3 axis,Color c,float strength){
 var l=Spawn("armour").AddComponent<Light>();
 l.type=LightType.Directional;l.cullingMask=1<<8;l.color=c;l.intensity=strength;l.transform.rotation=Quaternion.LookRotation(-axis);
}
PortraitLight(new Vector3(-1.7f,1.3f,-1.55f),new Color(.94f,.83f,.7f),.86f);
PortraitLight(new Vector3(1.9f,2f,1.21f),new Color(.63f,.77f,1),1.25f);
int frame=0;
void Take(string role,string clip,float seconds,float yaw,float range,float elevation,int gear=0,int repeats=1,float travel=0){
 var origin=role=="Ferryman"?new Vector3(17,8,102):new Vector3(-1.37f,7,136);
 var dir=Quaternion.Euler(0,yaw,0);
 var hero=Model(role,origin,yaw);
 if(role!="Ferryman")Equip(hero,gear);
 int count=Mathf.RoundToInt(seconds*30);
 System.IO.File.AppendAllText(status,$"{frame} {role} {clip} {seconds}\n");
 for(int i=0;i<count*repeats;i++){
  float u=(float)(i%count)/count;
  Pose(hero,clip,u);
  if(role=="Oath")hero.transform.Find("Borrowed").gameObject.SetActive(clip=="Borrow"||clip=="Crash"&&u<.93f/2.15f);
  var p=origin+dir*Vector3.forward*(travel*i/count);hero.transform.position=p;
  var look=p+Vector3.up*elevation;
  Shoot(frame.ToString("D5"),p+Quaternion.Euler(0,role=="Oath"?-23f:role=="Ferryman"?13f:0,0)*new Vector3(.14f,1.41f,-range),look,40.5f);
  frame++;
 }
 UnityEngine.Object.DestroyImmediate(hero);
}
Take("Ferryman","Idle",2.1f,155,4.35f,1.43f);
Take("Ferryman","Sweep",1.70f,155,4.35f,1.43f);
Take("Ferryman","Heavy",2.17f,126,4.91f,1.65f);
Take("Ferryman","Stumble",.68f,196,4.64f,1.52f);
Take("Oath","StaffIdle",2.21f,151,3.78f,1.27f,2);
Take("Oath","StaffArt",1.26f,151,4.6f,1.53f,2);
Take("Oath","DaggerArt",.92f,145,3.19f,1f,1);
Take("Oath","Follow",1.45f,145,3.19f,1f,1);
Take("Oath","Draw",1.32f,159,4.08f,1.34f);
Take("Oath","Heavy",2.12f,152,4.15f,1.36f);
Take("Oath","Brace",.84f,176,4.23f,1.42f);
Take("Oath","Borrow",.52f,176,4.23f,1.42f);
Take("Oath","Crash",2.15f,176,4.24f,1.415f);
Take("Oath","Recover",.96f,176,4.24f,1.415f);
Take("Knight","Run",.6f,36,3.45f,1.12f,0,2,2.27f);
Take("Knight","TurnR",.225f,36,3.45f,1.12f);
Take("Knight","Roll",.54f,51,3.57f,.98f,0,1,2.62f);
Take("Knight","Reap",.93f,51,3.62f,1.15f);
Take("Knight","Stitch",.81f,71,3.03f,.98f,1);
Take("Knight","Repulse",.72f,41,3.91f,1.31f,2);
}finally{RenderTexture.active=old;RenderTexture.ReleaseTemporary(target);UnityEngine.Object.DestroyImmediate(tex);UnityEditor.SceneManagement.EditorSceneManager.ClosePreviewScene(scene);}
System.IO.File.AppendAllText(status,"complete");}catch(Exception e){System.IO.File.AppendAllText(status,e.ToString());}};return status;
