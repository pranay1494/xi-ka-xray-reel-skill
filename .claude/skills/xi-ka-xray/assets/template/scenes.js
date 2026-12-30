// DC, XI ka X-Ray #2. Scenes are numbered like the lines in script.json
const K=require((process.env.ENGINE||'../engine')+'/kit.js'),{TM,Y,CY,RD,AM,WH,INK,BGc,cl,L,P,w,A,cue,scans,at,tx,rr,shake,slam,pill,stamp,bg,card,row,head,crack,sparks,hero,title,impact,ya,bench,slots,fracture,report,board,next,make}=K;
// 0 hook: Pant is back, the 24 crore bowler, and one empty slot
const t24=cue('count',w(0,'₹24')),tO=w(0,'open'),tG=w(0,'laut'),tP=w(0,'par');cue('thud',tG+.12);cue('riser',tO);cue('hit',tO+.1);cue('crack',tO+.1);
function s0(c,t){const g=t>tO-.05,[a,b]=shake(t,tO+.1,32);bg(c,t,g?RD:Y,.42,640);c.save();c.translate(a,b);
 if(t<t24-.12){hero(c,'pant',t,{hh:470,y:300,bw:0});tx(c,'PANT',540,1075,250,WH,'BI','center',900);stamp(c,'GHAR WAPSI!',540,1225,120,Y,t,tG,-3);tx(c,'LUCKNOW SE TRADE • ₹15 CR',540,1330,52,'#B9C8DA','BE')}
 else if(t<tP-.05){const u=P(t,t24,.85,'io'),s=P(t,t24-.12,.25);hero(c,'baker',t,{hh:470,y:300,bw:0,a:s,t0:t24});at(c,540,1090,0,P(t,t24-.04,.2,'b'),c=>tx(c,'₹'+Math.round(24*u)+' CR',0,0,290,Y,'BI','center',940));tx(c,'SONNY BAKER',540,1205,96,WH,'BI');tx(c,'AUCTION KA DOOSRA SABSE MEHNGA PLAYER',540,1290,52,'#B9C8DA','BE')}
 else{card(c,290,700,470,850,'rahul',t,tP-.3,{role:'CAPTAIN'});const q=P(t,tP+.12,.3,'b');if(q>0)at(c,790,700,0,q,c=>card(c,0,0,470,850,'gap',t,tP+.1,{gn:'OPENER?',gr:'KHAALI SLOT'}));const z=slam(t,tO-.04);if(z)at(c,540,1290,-3,z,c=>pill(c,'OPEN KAUN KAREGA?',0,0,118,RD,WH,'center','BI'));sparks(c,t,tO+.1,790,700,46,RD,1500)}c.restore()}
// 1 title
cue('sweep',A(1)-.05);cue('ticks',A(1)-.1);cue('hit',w(1,'x-ray')+.13,.9);
const s1=(c,t)=>title(c,t,1);
// 2 the new bosses, then the captain on top of them
const B=[['ganguly',w(2,'head')],['yuvraj',w(2,'batting')],['vaas',w(2,'chaminda')-.1],['mishra',w(2,'amit')-.05]],tK=w(2,'naya');scans(B.map(b=>b[1]));cue('scan',tK);cue('hit',w(2,'kl')+.1,.6);
function s2(c,t){bg(c,t);const u=P(t,tK-.05,.3);B.forEach(([id,a],i)=>{const s=P(t,a-.12,.25,'b');if(s>0)at(c,290+(i%2)*500,590+Math.floor(i/2)*540,0,s,c=>card(c,0,0,476,516,id,t,a-.1,{dim:u,zoom:.46}))});head(c,t,'NAYE BOSS',A(2)-.05);if(u>0)at(c,540,L(1500,860,u),0,1,c=>card(c,0,0,640,920,'rahul',t,tK,{role:'NAYA CAPTAIN',s:'AXAR KI JAGAH',u:''}))}
// 3 top order with a hole in it
const T3=[w(3,'rahul')-.1,w(3,'teen')-.05,w(3,'doosra')-.05],t152=w(3,'152');scans(T3.slice(0,2));cue('hit',t152+.1,.6);cue('no',T3[2]+.2);cue('thud',T3[2]+.3);
function s3(c,t){bg(c,t,t>T3[2]?RD:Y);row(c,t,['rahul','pant','gap'],T3,'TOP ORDER',760,{2:{gn:'OPENER?',gr:'KAUN?'}});if(t<T3[1]-.05)stamp(c,'152* NOT OUT',540,1328,100,Y,t,t152,-4);if(t>t152&&t<T3[1]-.05)tx(c,'IPL MEIN KISI INDIAN KA SABSE BADA SCORE',540,1405,46,WH,'BE','center',940)}
// 4-5 middle order, finishers
const T4=[w(4,'sameer')-.15,w(4,'stubbs')-.1,w(4,'killer')-.05],T5=[w(5,'axar')-.15,w(5,'ashutosh')-.1];scans(T4);scans(T5);cue('ok',w(4,'miller')+.3);cue('ok',w(5,'tension')+.1);
const s4=(c,t)=>{bg(c,t);head(c,t,'MIDDLE ORDER',A(4)-.05);if(t<T4[0]-.02){const z=slam(t,A(4)-.02);if(z)at(c,540,700,0,z,c=>tx(c,'NO. 4 • 5 • 6',0,0,190,WH,'BI','center',960));stamp(c,'EKDAM SOLID',540,960,180,Y,t,w(4,'ekdam')-.05,-4)};if(t>T4[0]-.02)row(c,t,['rizvi','stubbs','miller'],T4,null)};
const s5=(c,t)=>{bg(c,t);head(c,t,'FINISHERS',A(5)-.05);row(c,t,['axar','ashutosh'],T5,null);stamp(c,'NO TENSION',540,1372,104,K.GR,t,w(5,'tension'),-3)};
// 6 Kuldeep leaves, Zeeshan comes, Ngidi leads the pace
const tKu=w(6,'kuldeep')-.2,tZ=w(6,'zeeshan')-.15,tN=w(6,'pace')-.05,t13=w(6,'13');scans([tKu,tZ,tN]);cue('thud',w(6,'gaya')+.1);cue('hit',t13+.1,.6);
function s6(c,t){bg(c,t);head(c,t,'BOWLING',A(6)-.05);const o=P(t,tZ-.02,.32,'io');if(o<1){at(c,L(540,-420,o),800,-8*o,1,c=>{card(c,0,0,640,960,'kuldeep',t,tKu,{dim:P(t,w(6,'gaya'),.2)});stamp(c,'TRADED',0,60,170,RD,t,w(6,'gaya')-.03,-10)})}
 if(t>tZ-.02)at(c,L(1080,0,o),0,0,1,c=>row(c,t,['zeeshan','ngidi'],[tZ+.05,tN],null));if(t>t13)stamp(c,'13 WICKET • TEAM MEIN TOP',540,1368,84,Y,t,t13-.02,-3)}
// 7 no Starc, so 24 crore on a bowler who has never played the IPL
const tS=w(7,'starc'),tNa=w(7,'nahi'),tB=w(7,'₹24'),tZe=w(7,'zero');cue('thud',tNa+.12);cue('count',tB);cue('riser',tZe,.8);cue('hit',tZe+.1);cue('no',tZe+.1);
function s7(c,t){const z=t>tZe-.03,[a,b]=shake(t,tZe+.1,30);bg(c,t,z||t<tB-.1?RD:Y,.4,640);c.save();c.translate(a,b);if(t<tB-.12){hero(c,'starc',t,{hh:450,y:300,bw:P(t,tNa,.25),t0:A(7)});tx(c,'STARC',540,1080,230,WH,'BI','center',900);stamp(c,'NAHI AAYEGA',540,1225,120,RD,t,tNa-.03,-3);tx(c,'IPL 2026: 6 MATCH, 11 WICKET',540,1335,54,'#B9C8DA','BE')}
 else{hero(c,'baker',t,{hh:450,y:300,bw:1,t0:tB});const u=P(t,tB,.85,'io');if(t<w(7,'ipl')-.1){tx(c,'₹'+Math.round(24*u)+' CR',540,1080,250,Y,'BI','center',940);tx(c,'SONNY BAKER • ENGLAND',540,1200,86,WH,'BI','center',940)}else{tx(c,'IPL MATCH KHELE',540,1010,100,WH,'BI');const s=slam(t,tZe-.03);if(s)at(c,540,1290,-4,s,c=>tx(c,'ZERO',0,0,330,RD,'BI'));sparks(c,t,tZe+.1,540,1180,44,RD,1500)}}c.restore()}
// 8 impact sub
const I=[w(8,'mukesh')-.2,w(8,'auqib')-.1];scans(I);cue('hit',w(8,'impact')+.1,.8);
const s8=(c,t)=>impact(c,t,['mukesh','nabi'],w(8,'impact'),I[0],I[1],'BOWLING KA 12TH MAN');
// 9 backups
const R9=[['PACE','Jamieson • Beardman • Unadkat','ok',w(9,'jamieson')-.1],['ALL-ROUNDER','Paul Walter • Vipraj Nigam','ok',w(9,'pace')],['OPENER','Sahil Parakh • umar 19 saal','no',w(9,'opener')-.15]];cue('ok',R9[0][3]+.3);cue('ok',R9[1][3]+.3);cue('no',R9[2][3]+.3);
const s9=(c,t)=>bench(c,t,R9,A(9));
// 10 overseas
const O={xi:w(10,'xi'),sq:w(10,'squad')};[0,1,2,3].forEach(k=>cue('blip',O.xi+k*.1));[0,1,2].forEach(k=>cue('blip',O.sq+.1+k*.12));
const s10=(c,t)=>slots(c,t,A(10),O);
// 11 fracture: Rahul's partner
const h=w(11,'fracture'),tp=w(11,'partner'),tSh=w(11,'prithvi')-.15,tPa=w(11,'khud')-.1;cue('riser',h);cue('hit',h+.1,1.1);cue('crack',h+.1);cue('thud',tp+.12);scans([tSh,tPa]);cue('no',w(11,'2024'));
function s11(c,t){fracture(c,t,A(11),h,t<tSh?'SABSE BADA GAP':'RAHUL KA PARTNER?',(c,t)=>{if(t<tSh-.05){if(t<w(11,'rahul')-.05)at(c,540,1060,-4,slam(t,h-.03),c=>tx(c,'FRACTURE!',0,0,290,RD,'BI','center',960));else{tx(c,'RAHUL KA',540,1000,130,WH,'BI');stamp(c,'PARTNER?',540,1190,200,RD,t,tp-.03,-3)}}
 else{const f=P(t,tPa-.05,.34,'io');card(c,L(540,290,f),790,L(640,480,f),L(960,900,f),'shaw',t,tSh);if(f>0)card(c,L(1350,790,f),790,480,900,'pant',t,tPa,{role:'YA PANT KHUD?',s:'NO. 3',u:'SE UPAR'});ya(c,540,790,P(t,tPa+.35,.25,'b'));if(t<tPa-.05)stamp(c,'2024 KE BAAD 0 IPL MATCH',540,1385,76,RD,t,w(11,'2024')-.03,-3)}},tSh-.05)}
// 12 report
const V=[['MIDDLE ORDER',.92,w(12,'middle'),w(12,'pass'),'PASS'],['PACE',.62,w(12,'pace'),w(12,'risky'),'RISKY'],['OPENING',.35,w(12,'opening'),w(12,'adhoori'),'ADHOORI']];cue('thud',V[0][3]+.12);cue('ok',V[0][3]+.12);cue('thud',V[1][3]+.12);cue('no',V[1][3]+.12);cue('hit',V[2][3]+.12,.6);cue('crack',V[2][3]+.34,.4);
const s12=(c,t)=>report(c,t,A(12),V);
// 13 full XI and the question
const tq=w(13,'shaw'),tq2=w(13,'pant');cue('ticks',A(13)-.1);cue('thud',tq+.1);cue('thud',tq2+.1);cue('hit',tq2+.1,.5);
function s13(c,t){board(c,t,A(13),{mark:{1:'?'}});if(t<tq-.05)at(c,540,1345,-2,slam(t,w(13,'rahul')-.05),c=>pill(c,'RAHUL KE SAATH KAUN?',0,0,100,WH,INK,'center','BI'));else{at(c,270,1350,-3,slam(t,tq-.03),c=>pill(c,'SHAW',0,0,140,RD,WH,'center','BI'));at(c,540,1340,0,P(t,tq2-.2,.2,'b'),c=>tx(c,'YA',0,0,76,WH,'BI'));at(c,810,1350,3,slam(t,tq2-.03),c=>pill(c,'PANT',0,0,140,Y,INK,'center','BI'));const u=P(t,tq2+.35,.3);c.save();c.globalAlpha=u;tx(c,'COMMENT KARO  •  AGLA X-RAY KIS TEAM KA?',540,1448,50,WH,'BE','center',960);c.restore();next(c,t,tq2+.6,1525)}}
const seq=[[0,s0],[A(1)-.12,s1],[A(2)-.15,s2],[A(3)-.15,s3],[A(4)-.12,s4],[A(5)-.12,s5],[A(6)-.12,s6],[A(7)-.12,s7],[A(8)-.14,s8],[A(9)-.14,s9],[A(10)-.14,s10],[A(11)-.14,s11],[A(12)-.16,s12],[A(13)-.18,s13]];
const notes=[[0,A(1)-.15,'Daam: IPL trade list aur auction, Dec 2026'],[A(2),A(3)-.2,'Source: ESPN, myKhel'],[A(3),A(4)-.15,'Stats: ESPNcricinfo, IPL 2026'],[A(4),A(9)-.2,'Probable XI: hamara analysis, auction ke baad ki squad se'],[A(9),A(11)-.2,'Squad: BCCI retention list + auction'],[A(11),A(12)-.2,'Shaw: 79 IPL match, sab 2018 se 2024 tak'],[A(12),A(13)-.2,'Rating: hamara apna analysis'],[A(13),99,TM.credit||'Photos: Wikimedia Commons (edited)']];
const end=A(13)+4.6;
module.exports=make(seq,notes,{music:{intro:A(1)-.05,half:[[A(10)-.1,h]],dark:[[h,A(12)-.1]],fills:[A(1),A(2),A(4),A(7),A(12),A(13)],end,mute:[[tO-.3,tO+.06],[A(1)-.16,A(1)-.03],[tZe-.22,tZe+.06],[h-.5,h+.08],[w(12,'aur')-.02,V[2][3]+.1]]}});
module.exports.cover=c=>{c.setTransform(1,0,0,1,0,0);bg(c,1);hero(c,'pant',1,{hh:520,y:270,bw:1})};
