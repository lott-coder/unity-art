from pathlib import Path
import subprocess,shutil,os
W=Path.cwd();d=W/'工序/倒地返修';R=W/'复核/倒地返修'
p=Path(os.environ['TEMP'])/'TSAtelier_301f7b0269c2'
s=(W/'工序/CheckCast.cs').read_text(encoding='utf8')
s=s[:s.index(' static int serial;')]+(d/'Verify.cs').read_text(encoding='utf8')+s[s.index(' static void Pic('):]
s=s[:s.index('   foreach(string n in new[]')]+'   Make("Qinghe");\n'+s[s.index('   Say("FINISHED'):]
s=s.replace('SceneManager.SetActiveScene(SceneManager.GetActiveScene());','').replace('人物与信物\\",V=', '人物与信物\\复核\\倒地返修\\",V=').replace('V+"Frame"','V+"RevisedDown"')
(d/'CheckCast.cs').write_text(s,encoding='utf8')
prefix="""
  var raw=AssetDatabase.LoadAllAssetsAtPath(D+"Qinghe.fbx").OfType<AnimationClip>().First(c=>c.name=="Down");
  var motion=AssetDatabase.LoadAssetAtPath<AnimationClip>(D+"Motions/Qinghe_Down.anim");
  var active=AnimationUtility.GetCurveBindings(motion).Where(b=>b.type==typeof(GameObject)).ToDictionary(b=>b,b=>AnimationUtility.GetEditorCurve(motion,b));
  var temp=Obj.Instantiate(raw);temp.hideFlags=HideFlags.None;temp.name="Down";
  foreach(var e in active)AnimationUtility.SetEditorCurve(temp,e.Key,e.Value);
  var hip=AnimationUtility.GetCurveBindings(temp).Single(b=>b.path=="Qinghe_Rig/Root/Hips"&&b.propertyName=="m_LocalPosition.y");
  var curve=AnimationUtility.GetEditorCurve(temp,hip);
  var keys=curve.keys;
  keys[0].outTangent+=.303f;
  keys[1].inTangent-=.222f;
  keys[1].outTangent+=.471f;
  keys[2].inTangent-=.271f;
  curve.keys=keys; AnimationUtility.SetEditorCurve(temp,hip,curve);
  EditorUtility.CopySerialized(temp,motion);EditorUtility.SetDirty(motion);AssetDatabase.SaveAssets();
"""
s=s.replace('  Say(Application.dataPath',prefix+'  Say(Application.dataPath').replace('Readback.txt','StudioChecks.txt').replace('Unity_','Studio_')
(p/'Assets/Editor/Assembly.cs').write_text(s,encoding='utf8')
cmd=[r'D:\Unity\Unity 2021.3.53f1\Editor\Unity.exe','-projectPath',str(p),'-batchmode','-forgetProjectPath','-quit','-executeMethod','TSCheck.Assemble','-logFile',str(R/'Trial.log')]
res=subprocess.run(cmd,cwd=p,timeout=230,creationflags=0x08000000)
print(res.returncode)
if res.returncode:print((R/'Trial.log').read_text(encoding='utf8',errors='replace')[-1500:])

