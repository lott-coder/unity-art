from pathlib import Path
import sys,os,subprocess,argparse,tempfile
p=Path("D:/やりたい放題/驮春记")
temp=Path(tempfile.gettempdir())/"tcValleyBuild"
temp.mkdir(exist_ok=True)
sys.path.insert(0,str(p/".unity-tools/脚手架/验收"))
import run_unity_tests as run
ed=Path("D:/Unity/Unity 2021.3.53f1/Editor/Unity.exe")
if __name__=='__main__':
    clone,lock=run.allocate_clone(p,argparse.Namespace(timeout=240,output=temp,editor=ed))
    with lock:
        assert clone in run.parrelsync_clones(p) and (clone/'Assets').samefile(p/'Assets')
        print(clone,flush=True)
        (temp/'target').write_text(str(clone),encoding='utf8')
        r=subprocess.Popen([str(ed),'-batchmode','-forgetProjectPath','-projectPath',str(clone),'-logFile',str(temp/'check.log')],creationflags=subprocess.CREATE_NO_WINDOW)
        print(r.pid,flush=True)
        r.wait()
