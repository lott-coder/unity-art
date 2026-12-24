# Art verification. Uses the project's allocator, commands and tests only.
from pathlib import Path
import os,sys,types,subprocess,shutil
root=Path('D:/やりたい放題/开放都市').resolve()
sys.path.insert(0,str(root/'.unity-tools/脚手架/验收'))
import run_unity_tests as tests
editor=Path('D:/Unity/Unity 2021.3.53f1/Editor/Unity.exe')
tmp=Path(os.environ['TEMP'])/'cy-pause-art-1224'
args=types.SimpleNamespace(timeout=520,clone_wait=3,editor=editor,parrelsync=None,output=tmp,platform='PlayMode',assembly=[],filter='Starter.Tests.Pause',nographics=False,strict_log=True)
version=tests.check_editor(root,editor)
known=list(tests.clone_directories(root))
dest=Path(__file__).resolve().parents[1]/'核验/倒影'/sys.argv[1]
dest.mkdir(parents=True,exist_ok=True)
with tests.test_project(root,args) as project:
 print('reserved',project,flush=True)
 if project not in known:(tmp/'owned-clone.txt').write_text(str(project.resolve()),encoding='utf8')
 assert project!=root and (project/'Assets').resolve()==root/'Assets' and (project/'ProjectSettings').resolve()==root/'ProjectSettings'
 if 'build' in sys.argv:
  # Only deployment files for the existing offline package. Keep an exact backup.
  if not (tmp/'restore').exists():shutil.copytree(root/'Assets/StreamingAssets/yoo',tmp/'restore')
  res=subprocess.run([str(editor),'-batchmode','-forgetProjectPath','-projectPath',str(project),'-executeMethod','Starter.Editor.GameBuilder.BuildContent','-quit','-logFile',str(tmp/(sys.argv[1]+'.log'))],timeout=420,creationflags=subprocess.CREATE_NO_WINDOW)
  print('Content build',res.returncode,flush=True)
  if res.returncode!=0:sys.exit(1)
 os.environ['STATION_PAUSE_OUTPUT']=str(dest)
 if 'frames' in sys.argv:os.environ['STATION_PAUSE_FRAMES']=str(tmp/sys.argv[1])
 if 'mcp' in sys.argv:
  os.environ['UNITY_MCP_ALLOW_BATCH']='1'
  p=subprocess.Popen([str(editor),'-batchmode','-forgetProjectPath','-projectPath',str(project),'-logFile',str(tmp/'mcp.log')],creationflags=subprocess.CREATE_NO_WINDOW)
  print('MCP PID',p.pid,flush=True);p.wait()
 else:
  sys.exit(tests.run_tests(args,project,version))

