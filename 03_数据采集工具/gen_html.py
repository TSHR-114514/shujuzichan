import json, pathlib

HERE = pathlib.Path(__file__).parent
data = json.loads((HERE / "data.json").read_text(encoding="utf-8"))
data_json = json.dumps(data, ensure_ascii=False, separators=(",", ":"))

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>东苑食堂 · 食客助手</title>
<style>
:root{
  --bg:#faf8f5; --surface:#fff; --ink:#2b2622; --muted:#8a8179; --line:#e8e1d8;
  --brand:#c8613a; --brand-soft:#fbe9e0; --open:#2e8b6b; --open-soft:#e4f3ec;
  --closed:#9a928a; --vacant:#b9b2aa; --shadow:0 2px 12px rgba(60,45,30,.07);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  font-size:14px;line-height:1.6}
button,input,select{font:inherit;color:inherit}
header{background:var(--surface);border-bottom:1px solid var(--line);padding:18px 20px 14px}
.hd{max-width:1100px;margin:0 auto}
.title-row{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
h1{font-size:21px;font-weight:600;margin:0;letter-spacing:.5px}
.sub{font-size:12px;color:var(--muted)}
.stats{display:flex;gap:18px;margin-top:10px;flex-wrap:wrap;font-size:12px;color:var(--muted)}
.stats b{color:var(--ink);font-size:15px;font-weight:600;margin-right:2px}
.toolbar{max-width:1100px;margin:0 auto;padding:16px 20px 4px}
.search{position:relative;margin-bottom:12px}
.search input{width:100%;padding:11px 14px 11px 38px;border:1px solid var(--line);border-radius:10px;
  background:var(--surface);outline:none;box-shadow:var(--shadow)}
.search input:focus{border-color:var(--brand)}
.search svg{position:absolute;left:13px;top:50%;transform:translateY(-50%);opacity:.45}
.filters{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.seg{display:inline-flex;background:var(--surface);border:1px solid var(--line);border-radius:9px;overflow:hidden}
.seg button{border:0;background:transparent;padding:7px 13px;cursor:pointer;font-size:13px;color:var(--muted);
  border-right:1px solid var(--line)}
.seg button:last-child{border-right:0}
.seg button.on{background:var(--brand);color:#fff;font-weight:500}
.sel{padding:7px 10px;border:1px solid var(--line);border-radius:9px;background:var(--surface);
  font-size:13px;cursor:pointer;outline:none}
main{max-width:1100px;margin:0 auto;padding:12px 20px 40px;display:grid;
  grid-template-columns:1fr 1.05fr;gap:18px;align-items:start}
@media(max-width:820px){main{grid-template-columns:1fr}}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);overflow:hidden}
.panel-hd{padding:12px 16px;border-bottom:1px solid var(--line);display:flex;justify-content:space-between;
  align-items:center;font-size:13px;font-weight:500}
.panel-hd .hint{font-size:11px;color:var(--muted);font-weight:400}
.mapwrap{padding:14px 16px 6px}
#floorMap{width:100%;height:auto;display:block}
.maplegend{display:flex;gap:14px;flex-wrap:wrap;padding:6px 16px 14px;font-size:11px;color:var(--muted)}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:4px;vertical-align:middle}
.list{max-height:640px;overflow-y:auto}
.card{display:flex;gap:11px;padding:11px 16px;border-bottom:1px solid var(--line);cursor:pointer;
  transition:background .15s;align-items:center}
.card:hover{background:#fdf7f2}
.card.sel{background:var(--brand-soft)}
.thumb{width:46px;height:46px;border-radius:8px;object-fit:cover;background:#f0ebe4;flex:none;
  display:flex;align-items:center;justify-content:center;overflow:hidden}
.thumb svg{opacity:.35}
.cinfo{flex:1;min-width:0}
.cname{font-weight:500;font-size:14px;display:flex;align-items:center;gap:7px;flex-wrap:wrap}
.cloc{font-size:11.5px;color:var(--muted);margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.badge{font-size:10px;padding:1px 7px;border-radius:20px;font-weight:500;white-space:nowrap}
.b-open{background:var(--open-soft);color:var(--open)}
.b-closed{background:#f0eeeb;color:var(--closed)}
.b-vacant{background:#f4f2ef;color:var(--vacant)}
.empty{padding:50px 20px;text-align:center;color:var(--muted)}
.note{max-width:1100px;margin:0 auto;padding:0 20px 40px;font-size:11.5px;color:var(--muted);line-height:1.8}
.note b{color:#6d645c}
/* modal */
.mask{position:fixed;inset:0;background:rgba(30,22,15,.4);display:none;align-items:center;
  justify-content:center;padding:20px;z-index:50}
.mask.show{display:flex}
.modal{background:var(--surface);border-radius:16px;max-width:420px;width:100%;max-height:88vh;
  overflow-y:auto;box-shadow:0 12px 40px rgba(0,0,0,.18)}
.mphoto{width:100%;height:200px;object-fit:cover;background:#f0ebe4;display:block}
.mbody{padding:18px 20px 22px}
.mbody h2{margin:0 0 4px;font-size:20px;font-weight:600}
.mmeta{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 16px}
.row{display:flex;padding:8px 0;border-top:1px solid var(--line);font-size:13px}
.row .k{color:var(--muted);width:74px;flex:none}
.row .v{flex:1}
.mclose{position:absolute;top:14px;right:14px;width:32px;height:32px;border-radius:50%;
  border:0;background:rgba(255,255,255,.9);cursor:pointer;font-size:20px;line-height:1;color:#555}
.modalbox{position:relative}
.disc{margin-top:14px;font-size:11px;color:var(--muted);background:#faf7f3;padding:9px 11px;border-radius:8px}
</style>
</head>
<body>
<header><div class="hd">
  <div class="title-row"><h1>东苑食堂 · 食客助手</h1><span class="sub">海口经济学院 · 三层档口检索与定位</span></div>
  <div class="stats">
    <span><b>__TOTAL__</b>处采集点</span>
    <span><b>__OPEN__</b>营业中</span>
    <span><b>__STALLS__</b>餐饮档口</span>
    <span>数据实采 2026-11-16</span>
  </div>
</div></header>

<div class="toolbar">
  <div class="search">
    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>
    <input id="q" type="text" placeholder="搜档口名或位置，如「热干面」「西侧入口」「麻辣烫」">
  </div>
  <div class="filters">
    <div class="seg" id="floorSeg">
      <button data-v="all" class="on">全部楼层</button><button data-v="0">1F</button>
      <button data-v="1">2F</button><button data-v="2">3F</button>
    </div>
    <div class="seg" id="statusSeg">
      <button data-v="all" class="on">全部状态</button><button data-v="营业中">营业中</button>
      <button data-v="歇业">歇业</button><button data-v="空置">空置</button>
    </div>
    <select class="sel" id="kindSel"><option value="all">全部类别</option>
      <option>档口</option><option>餐厅</option><option>其他</option><option>通道</option><option>卫生间</option>
    </select>
    <select class="sel" id="dirSel"><option value="all">全部方位</option>
      <option value="W">西侧</option><option value="N">北侧</option><option value="E">东侧</option><option value="S">南侧</option>
    </select>
  </div>
</div>

<main>
  <section class="panel">
    <div class="panel-hd"><span>楼层平面 · 档口落位</span><span class="hint" id="mapHint">点击圆点查看档口</span></div>
    <div class="mapwrap"><svg id="floorMap" viewBox="0 0 520 430" role="img" aria-label="楼层档口平面示意图"></svg></div>
    <div class="maplegend">
      <span><i class="dot" style="background:var(--open)"></i>营业中</span>
      <span><i class="dot" style="background:var(--closed)"></i>歇业</span>
      <span><i class="dot" style="background:var(--vacant)"></i>空置</span>
      <span><i class="dot" style="background:var(--brand)"></i>当前选中</span>
    </div>
  </section>
  <section class="panel">
    <div class="panel-hd"><span>档口列表</span><span class="hint" id="cnt">共 0 处</span></div>
    <div class="list" id="list"></div>
  </section>
</main>

<div class="note">
  <b>数据口径说明：</b>档口名称、类别、营业状态与相对位置来自 2026-11-16 学生实地采集（金山文档，共 104 行原始记录），实拍照片 12 张。<br>
  <b>定位说明：</b>平面上档口按采集的方位（西/北/东/南）与相对相邻关系顺序落位，<b>为方位示意，非测绘坐标</b>，仅用于快速判断大致方位。<br>
  <b>未包含：</b>菜品价格、营业时间、排队情况与评分数据（尚无可靠来源，未作填充）。
</div>

<div class="mask" id="mask"><div class="modalbox"><div class="modal" id="modal"></div></div></div>

<script>
const DATA = __DATA__;
const DIRNAME = {W:"西侧",N:"北侧",E:"东侧",S:"南侧"};
const FLOORNAME = {0:"1F",1:"2F",2:"3F"};
const statusClass = s => s==="营业中"?"b-open":s==="歇业"?"b-closed":"b-vacant";
const statusColor = s => s==="营业中"?"#2e8b6b":s==="歇业"?"#9a928a":"#b9b2aa";
let state = {floor:"all", status:"all", kind:"all", dir:"all", q:"", sel:null};

function filtered(){
  const q = state.q.trim().toLowerCase();
  return DATA.filter(x=>{
    if(state.floor!=="all" && x.floor!==+state.floor) return false;
    if(state.status!=="all" && x.status!==state.status) return false;
    if(state.kind!=="all" && x.kind!==state.kind) return false;
    if(state.dir!=="all" && x.dir!==state.dir) return false;
    if(q && !(x.name.toLowerCase().includes(q)||x.relative.toLowerCase().includes(q))) return false;
    return true;
  });
}

function icon(){return '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#8a8179" stroke-width="1.6"><path d="M3 21h18M5 21V7l7-4 7 4v14M9 21v-6h6v6"/></svg>'}

function renderList(rows){
  const el = document.getElementById("list");
  document.getElementById("cnt").textContent = "共 "+rows.length+" 处";
  if(!rows.length){el.innerHTML='<div class="empty">没有匹配的档口，换个关键词试试</div>';return;}
  el.innerHTML = rows.map(x=>`
    <div class="card ${state.sel===x.name?"sel":""}" data-n="${encodeURIComponent(x.name)}">
      <div class="thumb">${x.photo?'<img src="'+x.photo+'" style="width:100%;height:100%;object-fit:cover">':icon()}</div>
      <div class="cinfo">
        <div class="cname">${x.name}<span class="badge ${statusClass(x.status)}">${x.status}</span></div>
        <div class="cloc">${FLOORNAME[x.floor]} · ${DIRNAME[x.dir]} · ${x.kind} · ${x.relative}</div>
      </div>
    </div>`).join("");
  el.querySelectorAll(".card").forEach(c=>c.onclick=()=>{
    const x=DATA.find(d=>d.name===decodeURIComponent(c.dataset.n));select(x);
  });
}

function positions(items, floor){
  // 每层按方位分四边，边上按采集顺序（相邻关系）排布
  const cfg={W:{x:52,y0:70,y1:360},N:{x0:120,x1:400,y:52},E:{x:468,y0:70,y1:360},S:{x0:120,x1:400,y:378}};
  const out={};
  ["W","N","E","S"].forEach(d=>{
    const arr=items.filter(i=>i.dir===d);
    const c=cfg[d];
    arr.forEach((it,idx)=>{
      const t=arr.length===1?0.5:idx/(arr.length-1);
      let x,y;
      if(d==="W"){x=c.x;y=c.y0+(c.y1-c.y0)*t}
      if(d==="E"){x=c.x;y=c.y0+(c.y1-c.y0)*t}
      if(d==="N"){x=c.x0+(c.x1-c.x0)*t;y=c.y}
      if(d==="S"){x=c.x0+(c.x1-c.x0)*t;y=c.y}
      out[it.name]={x,y};
    });
  });
  return out;
}

function renderMap(rows){
  const svg=document.getElementById("floorMap");
  const floors = state.floor==="all" ? [0,1,2] : [+state.floor];
  let h="";
  floors.forEach((f,fi)=>{
    const items=rows.filter(x=>x.floor===f);
    const yOff=fi*140;
    h+=`<text x="12" y="${yOff+30}" font-size="13" font-weight="600" fill="#8a8179">${FLOORNAME[f]}</text>`;
    h+=`<rect x="40" y="${yOff+40}" width="440" height="96" rx="7" fill="#faf7f3" stroke="#e8e1d8" stroke-width="1"/>`;
    const pos=positions(items,f);
    items.forEach(it=>{
      const p=pos[it.name];
      if(!p) return;
      // 压扁到本层矩形内
      const x=p.x>=460?475:p.x<=55?48:p.x;
      const y=yOff+40+ (p.y-52)/326*88;
      const on=state.sel===it.name;
      const col=on?"#c8613a":statusColor(it.status);
      h+=`<g data-n="${encodeURIComponent(it.name)}" style="cursor:pointer">
        <circle cx="${x}" cy="${y}" r="${on?7:5}" fill="${col}" stroke="#fff" stroke-width="1.5"/>
        <title>${it.name} · ${it.status}</title></g>`;
    });
  });
  svg.setAttribute("viewBox",`0 0 520 ${floors.length*140+10}`);
  svg.innerHTML=h;
  svg.querySelectorAll("g[data-n]").forEach(g=>g.onclick=()=>{
    const x=DATA.find(d=>d.name===decodeURIComponent(g.dataset.n));select(x);
  });
}

function select(x){
  state.sel=x.name;
  renderList(filtered()); renderMap(filtered());
  const m=document.getElementById("modal");
  m.innerHTML=`
    ${x.photo?`<img class="mphoto" src="${x.photo}" alt="${x.name}">`:""}
    <div class="mbody" style="${x.photo?"":"padding-top:24px"}">
      <h2>${x.name}</h2>
      <div class="mmeta">
        <span class="badge ${statusClass(x.status)}">${x.status}</span>
        <span class="badge" style="background:#f4f1ec;color:#6d645c">${FLOORNAME[x.floor]} · ${DIRNAME[x.dir]}</span>
        <span class="badge" style="background:#f4f1ec;color:#6d645c">${x.kind}</span>
      </div>
      <div class="row"><span class="k">相对位置</span><span class="v">${x.relative}</span></div>
      <div class="row"><span class="k">采集时间</span><span class="v">2026-11-16 学生实采</span></div>
      <div class="disc">位置按采集方位与相邻关系落位，为方位示意，非测绘坐标。暂无菜品价格、营业时间与评分数据。</div>
    </div>`;
  document.getElementById("mask").classList.add("show");
}

function bindSeg(id,key){
  document.getElementById(id).querySelectorAll("button").forEach(b=>{
    b.onclick=()=>{
      document.getElementById(id).querySelectorAll("button").forEach(x=>x.classList.remove("on"));
      b.classList.add("on"); state[key]=b.dataset.v; state.sel=null; refresh();
    };
  });
}
bindSeg("floorSeg","floor"); bindSeg("statusSeg","status");
document.getElementById("kindSel").onchange=e=>{state.kind=e.target.value;state.sel=null;refresh()};
document.getElementById("dirSel").onchange=e=>{state.dir=e.target.value;state.sel=null;refresh()};
document.getElementById("q").oninput=e=>{state.q=e.target.value;state.sel=null;refresh()};
document.getElementById("mask").onclick=e=>{if(e.target.id==="mask")document.getElementById("mask").classList.remove("show")};
document.addEventListener("keydown",e=>{if(e.key==="Escape")document.getElementById("mask").classList.remove("show")});
function refresh(){const rows=filtered();renderList(rows);renderMap(rows)}
refresh();
</script>
</body></html>'''

html = (TPL.replace("__DATA__", data_json)
           .replace("__TOTAL__", str(len(data)))
           .replace("__OPEN__", str(sum(1 for x in data if x["status"] == "营业中")))
           .replace("__STALLS__", str(sum(1 for x in data if x["kind"] == "档口"))))

out = HERE / "index.html"
out.write_text(html, encoding="utf-8")
print("written:", out, len(html), "chars")
