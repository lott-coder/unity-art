"""三维关节投影。统一肢段长度，保留各自动作方向，不使用外部角色网格。"""
import numpy as np
import cv2

def norm(a):
    return np.linalg.norm(a,axis=-1,keepdims=True)


def unit(a):
    return a / np.maximum(norm(a),1e-9)


def standard(p):
    hip = (p[:,4]+p[:,10])/2
    shoulders = (p[:,7]+p[:,13])/2
    L = (norm(p[:,4]-p[:,5])+norm(p[:,5]-p[:,6])).mean()
    root = hip.copy()
    root[:,2] = 0
    root[:,0] -= np.linspace(root[0,0],root[-1,0],len(p))
    root *= .81/L
    top = root + .46*unit(shoulders-hip)
    result = np.zeros_like(p)
    result[:,0] = root
    result[:,1] = top
    result[:,2] = top + .068*unit(p[:,2]-shoulders)
    result[:,3] = top + .185*unit(p[:,3]-shoulders)
    for side,sign in [(0,1),(1,-1)]:
        k = 4+6*side
        result[:,k] = root + sign*.08*unit(p[:,4]-p[:,10])
        result[:,k+3] = top + sign*.17*unit(p[:,7]-p[:,13])
        for parent,child,length in [(k,k+1,.4),(k+1,k+2,.41),(k+2,16+side,.146),
                                    (k+3,k+4,.284),(k+4,k+5,.254)]:
            result[:,child] = result[:,parent]+length*unit(p[:,child]-p[:,parent])
    result[:,:,1] += .045-result[:,[6,12,16,17],1].min()
    return result


def paint(p, view, width=352, height=384, aa=2):
    w,h,b = width*aa,height*aa,height*aa/2.06
    depth=np.full((h,w),-1e4,np.float32)
    color=np.zeros((h,w,4),np.uint8)
    direction=np.array([1,.057,0]) if view=='side' else np.array([1.62,.755,-4.655])
    n=unit(direction)
    r=unit(np.cross([0.,1.,0.],n))
    u=np.cross(n,r)
    m=np.stack([r,-u,n],axis=1)
    def point(pos):
        return ((pos-[0,.895,.055])@m*b+[w/2,h/2,0]).astype(np.float32)
    def capsule(start,end,radius,shade,tip=None):
        a,c=point(start),point(end)
        R=b*radius
        Q=b*(tip or radius)
        pad=max(R,Q)+1
        x0,y0=np.maximum(0,np.floor(np.minimum(a,c)[:2]-pad)).astype(int)
        x1,y1=np.minimum([w,h],np.ceil(np.maximum(a,c)[:2]+pad)).astype(int)
        if x0>=x1 or y0>=y1:return
        sy,sx=np.ogrid[y0:y1,x0:x1]
        dx,dy,dz=c-a
        xx=sx.astype(np.float32)-a[0]
        yy=sy.astype(np.float32)-a[1]
        flat=dx*dx+dy*dy
        # 在射线方向取最近的球面，肢段两端半径可不同。
        t=((xx*dx+yy*dy)/max(.001,flat)).clip(0,1)
        rr=R+(Q-R)*t
        zz=np.sqrt(np.maximum(0,rr*rr-(xx-dx*t)**2-(yy-dy*t)**2))
        t=(t+dz*zz/np.sqrt(max(.001,flat*(flat+dz*dz)))).clip(0,1)
        rr=R+(Q-R)*t
        X,Y=(xx-dx*t)/rr,(yy-dy*t)/rr
        q=1-X*X-Y*Y
        Z=np.sqrt(q.clip(min=0))
        near=a[2]+dz*t+rr*Z
        block=depth[y0:y1,x0:x1]
        keep=(q>0)&(near>block)
        block[keep]=near[keep]
        lum=.58+.49*(-.38*X-.68*Y+.62*Z).clip(0,1)+.12*(1-Z)**3
        region=color[y0:y1,x0:x1]
        region[keep,:3]=(lum[keep,None]*shade).clip(0,255)
        region[keep,3]=255
    light=(228,227,210)
    middle=(143,169,187)
    for side,hue,leg in [(1,(108,137,153),(76,109,133)),(0,(255,161,78),(131,192,200))]:
        k=4+side*6
        capsule(p[k],p[k+1],.069,leg,.054)
        capsule(p[k+1],p[k+2],.052,leg,.033)
        capsule(p[k+2],p[16+side],.042,leg,.036)
        capsule(p[k+3],p[k+4],.049,hue,.039)
        capsule(p[k+4],p[k+5],.042,hue,.028)
        capsule(p[k+5],p[k+5]+unit(p[k+5]-p[k+4])*.05,.037,hue)
    capsule(p[4],p[10],.08,middle)
    capsule(p[0],p[1],.094,middle,.118)
    capsule(p[7],p[13],.058,light)
    capsule(p[1],p[3],.049,middle)
    capsule(p[3]-[0,.021,0],p[3]+[0,.027,0],.093,light)
    capsule(p[3]+[0,-.012,.071],p[3]+[0,-.015,.104],.021,light)
    # 在躯干上标胸口朝向，避免把前后看反。
    f=unit(np.cross(p[7]-p[13],p[1]-p[0]))
    center=p[1]*.82+p[0]*.18
    capsule(center+f*.11,center+f*.112,.021,(241,154,67))
    return cv2.resize(color,(width,height),interpolation=cv2.INTER_AREA)
