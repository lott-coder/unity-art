from pathlib import Path
import os,sys,tempfile,shutil,subprocess,types,json
P=Path(r'D:\やりたい放題\驮春记')
W=Path.cwd()/'工序/倒地返修'
sys.path.insert(0,str(P/'.unity-tools/脚手架/验收'))
import run_unity_tests as runner
editor=Path(r'D:\Unity\Unity 2021.3.53f1\Editor\Unity.exe')
opt=types.SimpleNamespace(timeout=320,output=W,editor=editor,parrelsync=None)
with runner.test_project(P,opt) as clone:
 print('Reserved',clone,flush=True)
 assert clone!=P and (clone/'Assets').resolve()==(P/'Assets').resolve()
 package=P/'Assets/SpringCast/Editor'
 assert not package.exists() and (clone/'Packages').resolve()!=(P/'Packages').resolve()
 package.mkdir()
 try:
  # (package/'package.json').write_text('{"name":"com.ts.castcheck","displayName":"Cast inspection","version":"1.0.0","unity":"2021.3"}')
  
  (package/'TSCheck.asmdef').write_text('{"name":"TSCheck","includePlatforms":["Editor"]}')
  shutil.copy(W/'CheckCast.cs',package/'Assembly.cs')
  args=[str(editor),'-projectPath',str(clone),'-batchmode','-forgetProjectPath','-quit','-executeMethod','TSCheck.Assemble','-logFile',str(W/'Check.log')]
  r=subprocess.run(args,cwd=clone,timeout=360,creationflags=0x08000000)
  print('exit',r.returncode)
 finally:
  for a in ['Assembly.cs','Assembly.cs.meta','TSCheck.asmdef','TSCheck.asmdef.meta','Editor.meta','package.json','package.json.meta']:
   (package/a).unlink(missing_ok=True)
  package.rmdir();package.with_suffix('.meta').unlink(missing_ok=True)



