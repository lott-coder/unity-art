from pathlib import Path
import sys, os, subprocess, json,shutil,types,tempfile,hashlib,time
sys.dont_write_bytecode=True
p=Path(r'D:/やりたい放題/驮春记')
src=Path(__file__).resolve().parent;desk=src.parent
editor=Path(r'D:/Unity/Unity 2021.3.53f1/Editor/Unity.exe')
sys.path.insert(0,str(p/'.unity-tools/脚手架/验收'))
import run_unity_tests as runner
out=desk/'Proof/ParrelSync';out.mkdir(exist_ok=True)
opt=types.SimpleNamespace(timeout=400,output=out,editor=editor,parrelsync=None)
os.environ['APRICOT_OUT']=str(out)
with runner.test_project(p,opt) as clone:
 print('Leased',clone,flush=True);assert clone!=p and (p/'Assets').resolve()==(clone/'Assets').resolve()
 module=p/'Assets/SpringUI/Editor'
 assert not module.exists() and not module.with_suffix('.meta').exists()
 module.mkdir()
 try:
  (module/'CheckFolio.asmdef').write_text(json.dumps(dict(name='ApricotUIProof4692',references=['UnityEngine.UI'],includePlatforms=['Editor'])),encoding='utf8')
  shutil.copy2(src/'Check.txt',module/'CheckFolio.cs')
  r=subprocess.run([str(editor),'-projectPath',str(clone),'-batchmode','-force-d3d11','-forgetProjectPath','-quit','-executeMethod','CheckFolio.Check','-logFile',str(out/'Readback.log')],cwd=clone,timeout=360,creationflags=0x08000000)
  print('Result',r.returncode,flush=True)
 finally:
  for f in ['CheckFolio.cs','CheckFolio.asmdef']:
   (module/f).unlink(missing_ok=True);(module/(f+'.meta')).unlink(missing_ok=True)
  module.rmdir();module.with_suffix('.meta').unlink(missing_ok=True)
 if r.returncode:sys.exit(r.returncode)
 print((out/'Audit.txt').read_text(encoding='utf8').splitlines()[-1])

