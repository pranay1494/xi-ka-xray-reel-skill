// loads fonts, the team's team.json and its cut-out photos (cut_<img>.png, turned black and white)
const {createCanvas,GlobalFonts,loadImage}=require('@napi-rs/canvas'),fs=require('fs');
for(const [f,n] of [['BC-BlackItalic','BI'],['BC-Black','BK'],['BC-ExtraBold','BE'],['BC-SemiBold','BS'],['Hindwght700','Hind'],['RozhaOne','Rozha']])GlobalFonts.registerFromPath(__dirname+'/fonts/'+f+'.ttf',n);
const DIR=require('path').resolve(process.env.TEAM_DIR||'.'),TM=JSON.parse(fs.readFileSync(DIR+'/team.json')),IM={},COL={},tex={};
async function init(){tex.grain=await loadImage(__dirname+'/grain.png');
 for(const [k,p] of Object.entries(TM.p)){const f=`${DIR}/cut_${p.img}.png`;if(!p.img)continue;if(!fs.existsSync(f)){console.error('no photo yet for',k,'- drawing the bat or ball icon');continue}const im=await loadImage(f),q=createCanvas(im.width,im.height),c=q.getContext('2d');c.drawImage(im,0,0);const d=c.getImageData(0,0,q.width,q.height),a=d.data;
  let lo=255,hi=0,h=new Array(256).fill(0),n=0;for(let i=0;i<a.length;i+=16)if(a[i+3]>200){const v=(a[i]*.35+a[i+1]*.5+a[i+2]*.15)|0;h[v]++;n++}let s=0;for(let v=0;v<256;v++){s+=h[v];if(s<n*.02)lo=v;if(s<n*.985)hi=v}
  for(let i=0;i<a.length;i+=4){let v=((a[i]*.35+a[i+1]*.5+a[i+2]*.15)-lo)/(hi-lo);v=Math.max(0,Math.min(1,v));v=Math.pow(v,.92);v=v*v*(3-2*v)*.45+v*.55;a[i]=12+v*243;a[i+1]=12+v*238;a[i+2]=16+v*222}c.putImageData(d,0,0);IM[k]=q;COL[k]=im}}
module.exports={createCanvas,init,TM,IM,COL,tex,DIR};
