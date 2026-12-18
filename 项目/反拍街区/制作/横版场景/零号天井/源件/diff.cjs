const fs=require('fs'),sharp=require('sharp')
const dir='../预览/Unity/'
;(async()=>{
 for(let [key,p,q] of [['A','ZeroCourt-align30','ZeroRift-align0'],['B','ZeroRift-align78','ZeroCourtLive-align0']]){
 let [a,b]=await Promise.all([p,q].map(k=>sharp(dir+k+'.png').removeAlpha().raw().toBuffer()))
 let cc=new Map,mx=0,ms=0,e=0,cnt=0,ma=0,bb=[1920,1080,0,0]
 for(let j=0;j<a.length;j++){
 let d=Math.abs(a[j]-b[j]),x=(j/3|0)%1920,y=j/5760|0; if(d>ma){ma=d;mx=x;ms=y}if(d>5){e++;let k=(x/32|0)*32+','+(y/32|0)*32;cc.set(k,(cc.get(k)||0)+1);bb[0]=Math.min(x,bb[0]);bb[1]=Math.min(y,bb[1]);bb[2]=Math.max(x,bb[2]);bb[3]=Math.max(y,bb[3])}
 if(d>0)cnt++
 a[j]=Math.min(255,d*24)
 }
 console.log([key,ma,mx,ms,cnt,e,bb,[...cc.entries()].sort((a,b)=>b[1]-a[1]).slice(0,12)])
 await sharp(a,{raw:{width:1920,height:1080,channels:3}}).extract({left:0,top:0,width:1920,height:540}).resize(960).png().toFile('../预览/改前/差'+key+'.png')
 }
})()
