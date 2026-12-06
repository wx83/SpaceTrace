/* SpaceTRACE index: shared chrome (nav, footer, icons, contribute window) and SVG charts. Numbers come from data/site.json (build_data.py). */
const $=s=>document.querySelector(s); const MODELS=["Gemini 4","Qwen3-Omni","AV-Flamingo"]; const MC={"Gemini 4":"#3B6FB6","Qwen3-Omni":"#8A64B5","AV-Flamingo":"#459678"};
const LC={L1:"#b9add3",L2:"#9484bd",L3:"#6a559f",L4:"#3d2670"}; const fmt=(v,d=1)=>v==null?"–":(+v).toFixed(d);
const BASE=()=>document.body.dataset.base||""; const REPO="https://github.com/wx83/SpaceTrace"; const ISSUE=REPO+"/issues/new?template=task-proposal.yml";
/* ---- icons: 24 px grid, stroke only. Use <i data-i="name"></i> in HTML or ic("name") in JS. */
const IC={
 target:'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
 eye:'<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
 help:'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.2a2.6 2.6 0 1 1 3.6 2.4c-.7.4-1.1 1-1.1 1.8"/><path d="M12 17h.01"/>',
 star:'<path d="M12 3l2.6 5.6 6 .8-4.4 4.2 1.1 6L12 16.8 6.7 19.6l1.1-6L3.4 9.4l6-.8z"/>',
 zap:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 layers:'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 12.5l9 5 9-5"/><path d="M3 17l9 5 9-5"/>',
 database:'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5"/><path d="M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>',
 chart:'<path d="M3 21h18"/><path d="M6 21V11"/><path d="M12 21V4"/><path d="M18 21v-7"/>',
 flow:'<rect x="3" y="3" width="6" height="6" rx="1.5"/><rect x="15" y="15" width="6" height="6" rx="1.5"/><path d="M9 6h5a4 4 0 0 1 4 4v5"/>',
 upload:'<path d="M12 16V4"/><path d="M7 9l5-5 5 5"/><path d="M4 20h16"/>',
 users:'<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.6 2.9-6 6.5-6s6.5 2.4 6.5 6"/><path d="M16 4.6a3.5 3.5 0 0 1 0 6.8"/><path d="M18 14.3c2.1.7 3.5 2.6 3.5 5.7"/>',
 user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
 doc:'<path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7"/><path d="M9 17h7"/>',
 ext:'<path d="M7 17L17 7"/><path d="M8 7h9v9"/>',
 sound:'<path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16 9a4 4 0 0 1 0 6"/><path d="M18.5 6.5a8 8 0 0 1 0 11"/>',
 video:'<rect x="3" y="6" width="13" height="12" rx="2"/><path d="M16 10l5-3v10l-5-3z"/>',
 history:'<path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/><path d="M12 7v5l3 2"/>',
 stairs:'<path d="M3 20h5v-5h5v-5h5V5h3"/>',
 shield:'<path d="M12 3l8 3v6c0 4.5-3.2 8-8 9-4.8-1-8-4.5-8-9V6z"/><path d="M9 12l2 2 4-4"/>',
 check:'<path d="M5 12l5 5 9-10"/>',
 glasses:'<circle cx="7" cy="15" r="3.5"/><circle cx="17" cy="15" r="3.5"/><path d="M10.5 15h3"/><path d="M3.5 15L5 6"/><path d="M20.5 15L19 6"/>',
 bot:'<rect x="5" y="8" width="14" height="11" rx="2"/><path d="M12 8V5"/><circle cx="12" cy="4" r="1"/><path d="M9.5 13v2"/><path d="M14.5 13v2"/>',
 pulse:'<path d="M3 12h4l3-8 4 16 3-8h4"/>',
 loop:'<path d="M20 11a8 8 0 0 0-14.3-4.3L4 8"/><path d="M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.3 4.3L20 16"/><path d="M20 20v-4h-4"/>',
 globe:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c3 3.2 3 14.8 0 18"/><path d="M12 3c-3 3.2-3 14.8 0 18"/>',
 cost:'<path d="M12 2v20"/><path d="M16.5 7c-1-1.5-2.6-2.2-4.5-2.2-2.5 0-4.5 1.3-4.5 3.4 0 5 9.5 2.6 9.5 7.6 0 2.1-2.2 3.4-5 3.4-2.2 0-4-.8-5-2.4"/>',
 terminal:'<path d="M4 6l6 6-6 6"/><path d="M12 19h8"/>',
 list:'<path d="M8 6h13"/><path d="M8 12h13"/><path d="M8 18h13"/><path d="M3.5 6h.01"/><path d="M3.5 12h.01"/><path d="M3.5 18h.01"/>',
 compass:'<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
 flag:'<path d="M5 21V4"/><path d="M5 4h12l-2.5 4 2.5 4H5"/>',
 home:'<path d="M3 11l9-8 9 8"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
 mail:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 arrow:'<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
 clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 grid:'<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>',
 chat:'<path d="M4 5h16v11H9l-5 4z"/>',
 lock:'<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
 pen:'<path d="M4 20l1-4L16 5l3 3L8 19z"/><path d="M14 7l3 3"/>',
 x:'<path d="M6 6l12 12"/><path d="M18 6L6 18"/>',
 kitchen:'<path d="M6 3v8"/><path d="M4 3v4a2 2 0 0 0 4 0V3"/><path d="M6 11v10"/><path d="M17 3c-2 1-3 3.5-3 6s1 3 3 3v9"/>',
 box:'<path d="M3 8l9-5 9 5v8l-9 5-9-5z"/><path d="M3 8l9 5 9-5"/><path d="M12 13v8"/>',
 scale:'<path d="M12 4v16"/><path d="M7 20h10"/><path d="M5 7h14"/><path d="M5 7l-2.5 6a3 3 0 0 0 5 0z"/><path d="M19 7l-2.5 6a3 3 0 0 0 5 0z"/>',
 award:'<circle cx="12" cy="9" r="6"/><path d="M8.5 14l-1.5 8 5-3 5 3-1.5-8"/>'
};
const ic=n=>`<svg class="i" viewBox="0 0 24 24" aria-hidden="true">${IC[n]||IC.target}</svg>`;
function icons(root){(root||document).querySelectorAll("i[data-i]").forEach(e=>{e.outerHTML=ic(e.dataset.i);});}
/* ---- nav and footer, the same on every page */
const NAV=[["index.html","Home"],["tasks.html","Data"],["results.html","Results"],["challenge.html","Challenge"],["pipeline.html","Pipeline"],["contribute.html","Contribute"],["blog/introducing-spacetrace.html","Blog"],["team.html","Team"],["faq.html","FAQ"]];
function chrome(){
  const b=BASE(), path=location.pathname, here=/\/$/.test(path)?"index.html":NAV.map(n=>n[0]).find(h=>path.endsWith("/"+h))||(path.endsWith("agreement.html")?"contribute.html":"");
  const n=$("#nav"); if(n) n.innerHTML=`<div class="nav"><div class="wrap"><a class="brand" href="${b}index.html"><span class="chip dark">${ic("layers")}</span>SpaceTRACE<small>PREVIEW</small></a><button class="menu" aria-label="Menu">Menu</button><nav>${NAV.map(([h,t])=>`<a href="${b}${h}"${h===here?' class="on"':""}>${t}</a>`).join("")}<a class="gh" href="${REPO}">GitHub ${ic("ext")}</a></nav></div></div>`;
  const f=$("#foot"); if(f) f.innerHTML=`<footer><div class="wrap"><div><div class="brand"><span class="chip dark">${ic("layers")}</span>SpaceTRACE</div><p style="margin-top:10px">A multimodal exam: how a model uses different sensor inputs to understand the world and interact with it to complete a goal. Built on HD-EPIC and Aria Everyday Activities. Numbers are generated from the v35_final result files.</p><p>© 2026 SpaceTRACE · Preview v0.1 · <span class="ph">[placeholder: license, venue]</span></p></div>
<div><h5>Site</h5>${NAV.map(([h,t])=>`<a href="${b}${h}">${t}</a>`).join("")}</div>
<div><h5>Project</h5><a href="${REPO}">GitHub</a><a href="${b}agreement.html">Contributor Agreement</a><a href="#">Dataset on Hugging Face [placeholder]</a><a href="#">Paper [placeholder]</a><a href="https://hd-epic.github.io/">HD-EPIC</a><a href="https://www.projectaria.com/datasets/aea/">Aria Everyday Activities</a></div></div></footer>`;
  const m=$(".menu"); if(m) m.onclick=()=>$(".nav nav").classList.toggle("open");
}
/* ---- contribute window: collects the basics, then opens the GitHub proposal form prefilled. Nothing is sent from this page. */
const SRC_OPTS=["HD-EPIC (new recipe step)","Aria Everyday Activities (new clip)","My own recording (PATH A)","Other public dataset"];
const LIC_OPTS=["CC BY 4.0 (anyone, any purpose, attribution)","CC BY-SA 4.0 (attribution, share-alike)","CC BY-NC 4.0 (non-commercial; matches HD-EPIC / AEA)","CC BY-NC-SA 4.0 (non-commercial, share-alike)","Same as the upstream dataset","Research-only, custom: items and timestamps only, no clip hosting"];
const PART_OPTS=["P0 · Evaluate only: scores and traces published; recording, clips, items and references stay private","P1 · Held-out benchmark: items and references available to developers on request, no-training clause; clips stay private","P2 · Public benchmark: clips, items and references in the public release under my license; evaluation only","P3 · Open data: public release, and the Project may use the task in training / fine-tuning splits"];
function proposalUrl(v){const q=new URLSearchParams(); q.set("template","task-proposal.yml"); if(v.goal) q.set("title","[Task] "+v.goal.slice(0,70)); ["contributor","source","data_license","participation","goal","recording"].forEach(k=>{if(v[k]) q.set(k,v[k]);}); return REPO+"/issues/new?"+q.toString();}
function contribWindow(){
  if($("#cwin")) return $("#cwin"); const d=document.createElement("dialog"); d.id="cwin"; d.className="win"; const opt=a=>a.map(o=>`<option>${o}</option>`).join("");
  d.innerHTML=`<div class="wh"><span class="chip">${ic("upload")}</span><h3>Contribute your data</h3><button class="x" type="button" aria-label="Close">${ic("x")}</button></div>
<form><div class="steps3"><span class="on">${ic("pen")} 1 · Describe it here</span><span>${ic("shield")} 2 · Sign the agreement on GitHub</span><span>${ic("users")} 3 · We review together</span></div>
<label>Data source<select name="source">${opt(SRC_OPTS)}</select></label>
<label>Goal of the task <small>one sentence, the official task text if there is one</small><textarea name="goal" placeholder="e.g. Peel carrots and add chicken stock to the pan" required></textarea></label>
<label>Recording and span <small>dataset id, clip name or link, start and end time</small><input name="recording" placeholder="e.g. P01-20240202-110250, 03:10 to 10:02"></label>
<label>Data license you choose<select name="data_license">${LIC_OPTS.map(o=>`<option${/^Same as/.test(o)?" selected":""}>${o}</option>`).join("")}</select></label>
<label>How far your data takes part<select name="participation">${opt(PART_OPTS)}</select></label>
<label>Your name and affiliation<input name="contributor" placeholder="Name, institution"></label>
<p class="fine">Nothing is uploaded from this page. The button opens the proposal form on GitHub with these answers filled in. There you confirm the <a href="${BASE()}agreement.html">Contributor Agreement</a> and submit. The default participation level keeps your recording private.</p>
<div class="cta" style="margin-top:4px"><button class="btn pri" type="submit">Continue on GitHub ${ic("ext")}</button><a class="btn" href="${BASE()}contribute.html">How contributing works</a></div></form>`;
  document.body.appendChild(d); d.querySelector(".x").onclick=()=>d.close(); d.addEventListener("click",e=>{if(e.target===d) d.close();});
  d.querySelector("form").addEventListener("submit",e=>{e.preventDefault(); const v=Object.fromEntries(new FormData(e.target).entries()); window.open(proposalUrl(v),"_blank","noopener");});
  return d;
}
function wire(){document.querySelectorAll("[data-contrib]").forEach(b=>{b.addEventListener("click",e=>{e.preventDefault(); const d=contribWindow(); d.showModal?d.showModal():(location.href=ISSUE);});});}
document.addEventListener("DOMContentLoaded",()=>{chrome(); icons(); wire(); if(location.hash==="#contribute-window"&&$("[data-contrib]")) $("[data-contrib]").click();});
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
  const CC=opts.colors||["#cfcdd6","#4b2e83","#2e7d4f","#b4382f"]; let s=svgOpen(W,H);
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

window.ST={loadData,staircase,groupedBars,dotsErr,pyramidBars,MODELS,MC,fmt,ic,icons,proposalUrl,contribWindow,ISSUE,REPO};
