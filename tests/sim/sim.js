(opts)=>{const N=window.__np,S=N.S,{SP,PACKS,ZONES,UPS,HT}=N;const every=opts.every||5,days=opts.days||14,dt=60,awake=opts.awake||16;
 S.tut=99;S.c=120;S.dn=[];S.inc=[];S.lv=1;S.xp=0;S.up=UPS.map(()=>0);S.stt={h:0,pet:0,sold:0};S.obj=[];S.dex={};S.earn=0;S.regc=[];S.tv=2;S.zn=[0];S.z=0;
 const PRI=[0,4,1,0,5,0,3,6,4,1,7,5,0,3,6,2,9,12,13,8,14,15,10,11,16,17];
 let t=0,eggs=[],log=[],marks={},nextAct=0,news=[],lastSp=0,bio={};
 const sellB=z=>{for(const d of S.dn.filter(d=>d.g>=1&&!d.pipo&&(z==null||SP[d.sp].zo===z))){N.earnC(N.sellVal(d));S.stt.sold++;N.addXP(2+2*SP[d.sp].r)}S.dn=S.dn.filter(d=>d.g<1||d.pipo||(z!=null&&SP[d.sp].zo!==z))};
 const buyBio=()=>{const z=ZONES.findIndex((q,i)=>!N.owns(i));if(z<0)return;const q=ZONES[z];if(S.c>=q.cost*1.2){S.c-=q.cost;S.zn.push(z);N.addXP(100);bio[q.n]=+(t/3600).toFixed(1)}};
 const buyPack=()=>{const ok=PACKS.map((p,i)=>[p,i]).filter(([p])=>(p.z>=0||p.gold)&&!p.ss&&!p.gift&&(p.gold?S.lv>=8:N.owns(p.z))&&N.packOK(p)&&N.pcost(p)<=S.c);if(!ok.length)return false;
  ok.sort((a,b)=>N.pcost(b[0])-N.pcost(a[0]));const tz=ok.filter(([p])=>!p.gold);let pick=Math.random()<.5||!tz.length?ok[0]:tz[Math.random()*Math.min(3,tz.length)|0];if(Math.random()<.4){const L=S.zn.filter(z=>N.regSpLeft(z)>0);if(L.length){const mz=L[Math.random()*L.length|0],c=ok.filter(([p])=>p.z===mz&&!p.gold);if(c.length)pick=c[Math.random()*c.length|0]}}const [p,i]=pick;S.c-=N.pcost(p);const nE=S.up[15]&&Math.random()<.25?4:3;
  for(let k=0;k<nE;k++){const e=N.roll(p),sp=SP[e.sp];eggs.push({sp:e.sp,v:e.v,mx:p.mx,at:t+HT[sp.r]*(1+.3*sp.zo)*(1-.1*(S.up[5]||0))*N.rampH()})}return true};
 while(t<days*86400){N.grow(dt);N.income(dt);t+=dt;const hod=(t/3600)%24,on=hod<awake;
  if(t>=nextAct&&on){nextAct=t+every*60;
   for(const e of eggs.filter(e=>e.at<=t)){const z=SP[e.sp].zo;N.regDex(e.sp,e.v);S.stt.h++;N.addXP(5*(SP[e.sp].r+1)*(1+.3*z));e.done=1;
    if(!N.owns(z)){N.earnC(N.sellVal({sp:e.sp,v:e.v,mx:e.mx,g:0,q:1}));continue}
    if(N.inB(z)>=N.capB(z))sellB(z);
    if(N.inB(z)<N.capB(z))S.dn.push(N.prep({id:S.id++,sp:e.sp,v:e.v,mx:e.mx,g:0,x:.5,d:.5,pe:0}));else N.earnC(N.sellVal({sp:e.sp,v:e.v,g:0,q:1}))}
   eggs=eggs.filter(e=>!e.done);
   for(const z of S.zn)if(N.inB(z)>=N.capB(z)-1)sellB(z);
   buyBio();
   for(const i of N.objActive())if(N.objDone(i))N.claimObj(i);
   for(let z=0;z<ZONES.length;z++)if(!S.regc.includes(z)&&N.regSpLeft(z)===0){S.regc.push(z)}
   for(let g=0;g<40;g++){const q=N.UP5.filter(q=>S.up[q[0]]<UPS[q[0]].max&&S.c*.3>=N.upCost(q[0])).sort((x,y)=>N.upCost(x[0])-N.upCost(y[0]))[0];if(!q)break;S.c-=N.upCost(q[0]);S.up[q[0]]++}
   S.own=S.own||[];for(const q of N.PARK)if(!S.own.includes(q.k)&&S.c*.4>=q.c){S.c-=q.c;S.own.push(q.k);bio[q.n]=+(t/3600).toFixed(1)}
   if(eggs.length+3<=N.incCap()&&!(ZONES.find((q,i)=>!N.owns(i)&&S.lv>=q.lv)&&Math.random()<.6))while(eggs.length+3<=N.incCap()&&buyPack()){}
  }
  const sc=N.spCount();if(sc>lastSp){news.push(t);lastSp=sc}
  for(const L of [10,20,30,50,70,90,100,110])if(!marks[L]&&N.spCount()>=L)marks[L]=+(t/3600).toFixed(1);
  if(t%(3600*24)===0)log.push({d:t/86400,lv:S.up.reduce((a,b)=>a+b,0),c:Math.round(S.c),rate:Math.round(N.rateTot()*60),sp:sc,bios:S.zn.length});
 }
 return {miss:SP.map((q,i)=>[q.n,q.r,q.zo,q.ss]).filter((q,i)=>!q[3]&&![0,1,2,3].some(v=>S.dex[i+"-"+v])),marks,bio,log,final:{lv:S.lv,sp:N.spCount(),fam:N.famDone(),c:Math.round(S.c)},firstSp:news.slice(0,10).map(x=>+(x/60).toFixed(0))}}
