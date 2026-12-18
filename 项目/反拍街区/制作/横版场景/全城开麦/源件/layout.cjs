
const fs=require('fs'),sharp=require('sharp'),path=require('path'),listing=require('./streets.json')
async function run(s){
 let parts=[]
 for(let [j,i] of s.entries()){
 let key=listing[+i][0],pics=[]
 let base='烘焙/'+key+'_'
 for(let [f,w,h,x,y] of [['Sky',4832,660,-552,-252],['Streetwall',7710,660,-552,-252],['Ground',7452,372,-552,504],['Rim',7976,352,-552,864]]){
 let src=f==='Streetwall'?'../预览/'+key+'-layout.svg':base+f+'.png'
 let img=sharp(src)
 let width=Math.round(w*(f==='Ground'||f==='Rim'?108/81:108/90)*.25),height=Math.round(h*(f==='Ground'||f==='Rim'?108/81:108/90)*.25)
 pics.push(await img.resize(width,height,{fit:'fill'}).png().toBuffer())
 }
 for(let k=0;k<3;k++){
 let images=[]
 for(let [d,input] of pics.entries()){
 let left=Math.round((-552-3456*k*[.4,.9,1,1.1][d])*.25),top=[-63,-63,126,216][d]
 images.push({input:await sharp(input).extract({left:-left,top:Math.max(0,-top),width:480,height:d<2?135:d===2?93:54}).png().toBuffer(),left:0,top:Math.max(0,top)})
 }
 let input=await sharp({create:{width:480,height:270,channels:3,background:'#150820'}}).composite(images).png().toBuffer()
 parts.push({input,left:k*484,top:j*274})
 }
 }
 await sharp({create:{width:1448,height:s.length*274-4,channels:3,background:'#0c0a14'}}).composite(parts).png().toFile('../预览/构图'+s[0]+'.png')
}
run(process.argv.slice(2))

