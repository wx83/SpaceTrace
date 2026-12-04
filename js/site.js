/* SpaceTRACE index: renders every number and chart from data/site.json (built by build_data.py). */
const $=s=>document.querySelector(s); const MODELS=["Gemini 4","Qwen3-Omni","AV-Flamingo"]; const MC={"Gemini 4":"#3B6FB6","Qwen3-Omni":"#8A64B5","AV-Flamingo":"#459678"};
const LC={L1:"#8fb3e0",L2:"#6f9fd3",L3:"#3f6fb0",L4:"#1e3f73"}; const fmt=(v,d=1)=>v==null?"–":(+v).toFixed(d);
document.addEventListener("DOMContentLoaded",()=>{const m=$(".menu"); if(m) m.onclick=()=>$(".nav nav").classList.toggle("open"); document.querySelectorAll(".nav nav a").forEach(a=>{if(a.getAttribute("href")===location.pathname.split("/").pop()||(a.getAttribute("href")==="index.html"&&/\/$/.test(location.pathname))) a.classList.add("on");});});
async function loadData(){const base=document.body.dataset.base||""; return fetch(base+"data/site.json").then(r=>r.json());}
/* ---- svg helpers */
const svgOpen=(w,h)=>`<svg class="chart" viewBox="0 0 ${w} ${h}" xmlns="http://www.w3.org/2000/svg">`;
const txt=(x,y,s,o={})=>`<text x="${x}" y="${y}" font-size="${o.fs||11}" fill="${o.fill||"var(--mut)"}" text-anchor="${o.a||"start"}" font-weight="${o.fw||400}" dominant-baseline="${o.db||"auto"}">${s}</text>`;
/* staircase: x = attempt order, y = tier */
function staircase(tr){
  const W=560,H=250,L=56,R=16,T=18,B=46; const A=tr.attempts; const xs=i=>L+(W-L-R)*(i+0.5)/A.length, ys=t=>T+(H-T-B)*(4-t)/3;
  let s=svgOpen(W,H);
  for(let t=1;t<=4;t++) s+=`<line x1="${L}" x2="${W-R}" y1="${ys(t)}" y2="${ys(t)}" stroke="var(--line)"/>`+txt(L-8,ys(t)+4,"T"+t,{a:"end",fw:600});
  s+=`<line x1="${L}" x2="${W-R}" y1="${ys(tr.boundary)}" y2="${ys(tr.boundary)}" stroke="var(--acc)" stroke-dasharray="5 4"/>`+txt(W-R,ys(tr.boundary)-6,`boundary = T${tr.boundary}`,{a:"end",fill:"var(--acc)",fw:600});
  const sc=A.filter(a=>a.scored); let path="";
  sc.forEach((a,k)=>{const i=A.indexOf(a); path+=(k?"L":"M")+xs(i)+" "+ys(a.tier)+" ";}); s+=`<path d="${path}" fill="none" stroke="var(--fg)" stroke-width="1.5" opacity=".5"/>`;
  A.forEach((a,i)=>{const x=xs(i),y=ys(a.tier);
    if(!a.scored) s+=`<circle cx="${x}" cy="${y}" r="7" fill="none" stroke="var(--mut)" stroke-dasharray="2 2"/>`+txt(x,y-12,"void",{a:"middle",fs:9.5});
    else if(a.verdict==="correct") s+=`<circle cx="${x}" cy="${y}" r="7" fill="var(--ok)"/>`;
    else s+=`<line x1="${x-6}" x2="${x+6}" y1="${y-6}" y2="${y+6}" stroke="var(--bad)" stroke-width="2.5"/><line x1="${x-6}" x2="${x+6}" y1="${y+6}" y2="${y-6}" stroke="var(--bad)" stroke-width="2.5"/>`;
    s+=txt(x,H-B+16,"Q"+(i+1),{a:"middle",fs:10.5,fw:600})+txt(x,H-B+30,"turn "+a.turn,{a:"middle",fs:9.5});});
  s+=txt(L,H-4,"● correct   ✕ wrong   ◌ voided by the blind test (re-asked once at the same tier, does not move the staircase)",{fs:10.5});
  return s+"</svg>";
}
/* grouped bars: rows = models, groups = conditions */
function groupedBars(rows,conds,opts={}){
  const W=560,H=240,L=44,R=12,T=22,B=58; const n=rows.length,m=conds.length; const gw=(W-L-R)/n, bw=Math.min(26,(gw-18)/m); const ymax=opts.ymax||100; const ys=v=>T+(H-T-B)*(1-v/ymax);
  const CC=opts.colors||["#c9d2dc","#3B6FB6","#2e7d4f","#b4382f"]; let s=svgOpen(W,H);
  for(let v=0;v<=ymax;v+=opts.step||25) s+=`<line x1="${L}" x2="${W-R}" y1="${ys(v)}" y2="${ys(v)}" stroke="var(--line)"/>`+txt(L-6,ys(v)+4,v,{a:"end",fs:10});
  rows.forEach((r,i)=>{const x0=L+gw*i+(gw-bw*m)/2; conds.forEach((c,j)=>{const v=r[c.key]; if(v==null)return; const x=x0+bw*j; s+=`<rect x="${x}" y="${ys(v)}" width="${bw-3}" height="${ys(0)-ys(v)}" fill="${CC[j]}" rx="2"/>`+txt(x+(bw-3)/2,ys(v)-4,fmt(v,opts.d==null?0:opts.d),{a:"middle",fs:9.5});});
    s+=txt(L+gw*i+gw/2,H-B+18,r.label,{a:"middle",fs:11,fw:600,fill:"var(--fg)"}); if(r.sub) s+=txt(L+gw*i+gw/2,H-B+32,r.sub,{a:"middle",fs:10});});
  conds.forEach((c,j)=>{const x=L+j*118; s+=`<rect x="${x}" y="${H-14}" width="11" height="11" fill="${CC[j]}" rx="2"/>`+txt(x+16,H-5,c.label,{fs:10.5});});
  return s+"</svg>";
}
/* dots with error bars: value ± sd */
function dotsErr(rows,opts={}){
  const W=560,H=250,L=44,R=12,T=18,B=54; const n=rows.length; const gw=(W-L-R)/n; const ymax=opts.ymax||100; const ys=v=>T+(H-T-B)*(1-v/ymax); let s=svgOpen(W,H);
  for(let v=0;v<=ymax;v+=opts.step||25) s+=`<line x1="${L}" x2="${W-R}" y1="${ys(v)}" y2="${ys(v)}" stroke="var(--line)"/>`+txt(L-6,ys(v)+4,v,{a:"end",fs:10});
  rows.forEach((r,i)=>{const x=L+gw*i+gw/2; const [v,sd]=r.v; const c=MC[r.model]; s+=`<line x1="${x}" x2="${x}" y1="${ys(v-sd)}" y2="${ys(v+sd)}" stroke="${c}" stroke-width="2"/><line x1="${x-7}" x2="${x+7}" y1="${ys(v-sd)}" y2="${ys(v-sd)}" stroke="${c}" stroke-width="2"/><line x1="${x-7}" x2="${x+7}" y1="${ys(v+sd)}" y2="${ys(v+sd)}" stroke="${c}" stroke-width="2"/><circle cx="${x}" cy="${ys(v)}" r="6" fill="${c}"/>`+txt(x,ys(v+sd)-7,`${fmt(v)} ± ${fmt(sd)}`,{a:"middle",fs:9.5});
    s+=txt(x,H-B+18,r.model,{a:"middle",fs:10.5,fw:600,fill:"var(--fg)"})+txt(x,H-B+32,r.dataset,{a:"middle",fs:10});});
  return s+"</svg>";
}
/* stacked pyramid bars per model */
function pyramidBars(P,ds){
  const rows=P.filter(p=>p.dataset===ds); const W=560,H=150,L=100,R=70,T=14,rh=34; let s=svgOpen(W,T+rows.length*(rh+10)+10); const xs=v=>L+(W-L-R)*v/2;
  rows.forEach((r,i)=>{const y=T+i*(rh+10); let x=L; ["L1","L2","L3","L4"].forEach(k=>{const w=xs(r[k])-L; s+=`<rect x="${x}" y="${y}" width="${w}" height="${rh}" fill="${LC[k]}"/>`; if(w>24) s+=txt(x+w/2,y+rh/2+4,r[k].toFixed(2),{a:"middle",fs:10,fill:"#fff",fw:600}); x+=w;});
    s+=txt(L-8,y+rh/2+4,r.model,{a:"end",fs:12,fw:600,fill:"var(--fg)"})+txt(x+8,y+rh/2+4,"Σ "+r.pyramid.toFixed(2),{fs:12.5,fw:700,fill:"var(--acc2)"});});
  for(let v=0;v<=2;v+=0.5) s+=txt(xs(v),T+rows.length*(rh+10)+6,v.toFixed(1),{a:"middle",fs:9.5});
  return s+"</svg>";
}
window.ST={loadData,staircase,groupedBars,dotsErr,pyramidBars,MODELS,MC,fmt};
