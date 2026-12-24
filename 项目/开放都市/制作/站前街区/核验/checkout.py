import sys,os,subprocess,time,hashlib
from pathlib import Path
p=Path('D:/やりたい放題/开放都市')
sys.path.insert(0,str(p/'.unity-tools/脚手架/验收'))
import run_unity_tests as u
clones=u.parrelsync_clones(p)
print(clones,flush=True)
q=u.reserve_idle(p,clones)
if not q: raise RuntimeError('Busy')
root,lock=q
assert (root/'Assets').resolve()==(p/'Assets').resolve() and (root/'ProjectSettings').resolve()==(p/'ProjectSettings').resolve()
folder=Path(os.environ['TEMP'])/'OpenTownEnv_a61d'
ident=hashlib.sha1((root/'Assets').as_posix().encode()).hexdigest()[:16]
print(root,ident,flush=True)
(folder/'active.txt').write_text(str(root)+'\n'+ident,encoding='utf8')
os.environ['UNITY_MCP_ALLOW_BATCH']='1'
u=subprocess.Popen(['D:/Unity/Unity 2021.3.53f1/Editor/Unity.exe','-batchmode','-forgetProjectPath','-projectPath',str(root),'-logFile',str(folder/'check.log')],creationflags=subprocess.CREATE_NO_WINDOW)
print(u.pid,flush=True)
u.wait()
lock.close()
