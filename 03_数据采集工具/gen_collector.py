import json, pathlib

HERE = pathlib.Path(__file__).parent
seed = json.loads((HERE / "seed.json").read_text(encoding="utf-8"))
seed_json = json.dumps(seed, ensure_ascii=False, separators=(",", ":"))

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1">
<title>东苑食堂 · 数据采集工具</title>
<style>
:root{
  --bg:#faf8f5;--surface:#fff;--ink:#2b2622;--muted:#8a8179;--line:#e8e1d8;
  --brand:#c8613a;--brand-soft:#fbe9e0;--open:#2e8b6b;--open-soft:#e4f3ec;
  --warn:#b8862a;--danger:#b5453a;--shadow:0 2px 12px rgba(60,45,30,.07);
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;background:var(--bg);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
  font-size:14px;line-height:1.6}
button,input,select,textarea{font:inherit;color:inherit}
header{background:var(--surface);border-bottom:1px solid var(--line);padding:16px 18px 12px}
.hd{max-width:900px;margin:0 auto}
.title-row{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
h1{font-size:20px;font-weight:600;margin:0}
.sub{font-size:12px;color:var(--muted)}
.stats{display:flex;gap:16px;margin-top:8px;flex-wrap:wrap;font-size:12px;color:var(--muted)}
.stats b{color:var(--ink);font-size:15px;font-weight:600;margin-right:2px}
.wrap{max-width:900px;margin:0 auto;padding:14px 18px 60px}
.panel{background:var(--surface);border:1px solid var(--line);border-radius:14px;
  box-shadow:var(--shadow);padding:16px;margin-bottom:14px}
.panel h2{font-size:14px;font-weight:600;margin:0 0 12px;display:flex;align-items:center;gap:8px}
.panel h2 .tag{font-size:10px;color:var(--muted);font-weight:400;background:#f4f1ec;padding:1px 7px;border-radius:20px}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:11px}
.grid .full{grid-column:1/-1}
@media(max-width:600px){.grid{grid-template-columns:1fr}}
label{display:block;font-size:11.5px;color:var(--muted);margin-bottom:4px}
label .req{color:var(--brand)}
input[type=text],select,textarea{width:100%;padding:9px 11px;border:1px solid var(--line);
  border-radius:8px;background:#fff;outline:none}
input[type=text]:focus,select:focus,textarea:focus{border-color:var(--brand)}
textarea{resize:vertical;min-height:52px}
.photo-row{display:flex;gap:10px;align-items:center}
.photo-prev{width:64px;height:64px;border-radius:8px;object-fit:cover;background:#f0ebe4;flex:none}
.photo-prev.empty{display:flex;align-items:center;justify-content:center;color:#bdb5ac;font-size:24px}
.filebtn{display:inline-flex;align-items:center;justify-content:center;padding:9px 14px;
  border:1px solid var(--brand);color:var(--brand);border-radius:8px;cursor:pointer;background:#fff}
.filebtn input{display:none}
.btn{border:0;border-radius:8px;padding:9px 16px;cursor:pointer;font-weight:500;font-size:13px}
.btn-pri{background:var(--brand);color:#fff}
.btn-pri:hover{background:#b2512d}
.btn-ghost{background:#f4f1ec;color:#6d645c}
.btn-ghost:hover{background:#ebe5dc}
.btn-danger{background:#f9ebe9;color:var(--danger)}
.actions{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
.toolbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.toolbar input[type=text]{flex:1;min-width:140px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff}
.seg button{border:0;background:transparent;padding:8px 11px;cursor:pointer;font-size:12px;color:var(--muted);
  border-right:1px solid var(--line)}
.seg button:last-child{border-right:0}
.seg button.on{background:var(--brand);color:#fff}
.list{max-height:none}
.rec{display:flex;gap:11px;padding:10px 0;border-bottom:1px solid var(--line);align-items:center}
.rec:last-child{border-bottom:0}
.rec .thumb{width:48px;height:48px;border-radius:7px;object-fit:cover;background:#f0ebe4;flex:none}
.rec .ph{width:48px;height:48px;border-radius:7px;background:#f0ebe4;flex:none;display:flex;
  align-items:center;justify-content:center;color:#bdb5ac;font-size:20px}
.rinfo{flex:1;min-width:0}
.rname{font-weight:500;display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.rloc{font-size:11px;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.badge{font-size:10px;padding:1px 7px;border-radius:20px;font-weight:500;white-space:nowrap}
.b-open{background:var(--open-soft);color:var(--open)}
.b-closed{background:#f0eeeb;color:var(--muted)}
.b-vacant{background:#f4f2ef;color:#b9b2aa}
.b-edit{background:var(--brand-soft);color:var(--brand)}
.iconbtn{border:0;background:transparent;cursor:pointer;color:var(--muted);padding:4px 6px;border-radius:6px;font-size:12px}
.iconbtn:hover{background:#f4f1ec;color:var(--ink)}
.dataops{display:flex;gap:8px;flex-wrap:wrap}
.dataops .btn{flex:1;min-width:120px}
.toast{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);background:#2b2622;color:#fff;
  padding:10px 18px;border-radius:24px;font-size:13px;opacity:0;pointer-events:none;transition:opacity .2s;z-index:99;max-width:90vw;text-align:center}
.toast.show{opacity:1}
.note{font-size:11.5px;color:var(--muted);line-height:1.8}
.note b{color:#6d645c}
.counter{font-size:12px;color:var(--muted);margin-top:8px}
.empty{padding:32px 10px;text-align:center;color:var(--muted)}
.help{background:#faf7f3;border:1px solid var(--line);border-radius:10px;padding:11px 13px;font-size:12px;color:#6d645c;line-height:1.8}
</style>
</head>
<body>
<header><div class="hd">
  <div class="title-row"><h1>东苑食堂 · 数据采集工具</h1><span class="sub">现场录入档口数据 · 本地保存 · 导出汇总</span></div>
  <div class="stats">
    <span><b id="stTotal">0</b>条记录</span>
    <span><b id="stOpen">0</b>营业中</span>
    <span><b id="stPhoto">0</b>带照片</span>
    <span id="stSaved">尚未保存</span>
  </div>
</div></header>

<div class="wrap">
  <section class="panel">
    <h2>采集录入 <span class="tag" id="formMode">新增模式</span></h2>
    <div class="help">现场采集：逐项填写档口信息，拍照后会自动压缩到手机本地。填完点「保存记录」，数据存到本机浏览器，换设备请用导出/导入 JSON。</div>
    <form id="form" style="margin-top:12px">
      <div class="grid">
        <div class="full">
          <label>档口名称 <span class="req">*必填</span></label>
          <input type="text" id="f_name" placeholder="如：正宗武汉热干面 / 许鲜包子" required>
        </div>
        <div>
          <label>楼层 <span class="req">*</span></label>
          <select id="f_floor"><option value="0">1F 一层</option><option value="1">2F 二层</option><option value="2">3F 三层</option></select>
        </div>
        <div>
          <label>方位 <span class="req">*</span></label>
          <select id="f_dir"><option value="W">西侧 W</option><option value="N">北侧 N</option><option value="E">东侧 E</option><option value="S">南侧 S</option></select>
        </div>
        <div>
          <label>类别 <span class="req">*</span></label>
          <select id="f_kind"><option>档口</option><option>餐厅</option><option>其他</option><option>通道</option><option>卫生间</option></select>
        </div>
        <div>
          <label>营业状态 <span class="req">*</span></label>
          <select id="f_status"><option>营业中</option><option>歇业</option><option>空置</option></select>
        </div>
        <div class="full">
          <label>相对位置描述</label>
          <input type="text" id="f_relative" placeholder="如：西侧入口第一家 / 左侧许鲜包子，右侧极上鲜茶">
        </div>
        <div class="full">
          <label>现场照片（自动压缩，可不传）</label>
          <div class="photo-row">
            <img id="photoPrev" class="photo-prev empty" alt="照片预览">+
            <label class="filebtn">拍照 / 选图<input type="file" id="f_photo" accept="image/*" capture="environment"></label>
            <button type="button" class="iconbtn" id="clearPhoto">清除</button>
          </div>
        </div>
      </div>
      <div class="actions">
        <button type="submit" class="btn btn-pri" id="saveBtn">保存记录</button>
        <button type="button" class="btn btn-ghost" id="cancelEdit" style="display:none">取消编辑</button>
      </div>
    </form>
  </section>

  <section class="panel">
    <h2>采集记录 <span class="tag" id="listCnt">0 条</span></h2>
    <div class="toolbar">
      <input type="text" id="q" placeholder="搜索名称或位置描述">
      <div class="seg" id="fltFloor">
        <button data-v="all" class="on">全部</button><button data-v="0">1F</button><button data-v="1">2F</button><button data-v="2">3F</button>
      </div>
      <div class="seg" id="fltStatus">
        <button data-v="all" class="on">全状态</button><button data-v="营业中">营业中</button><button data-v="歇业">歇业</button><button data-v="空置">空置</button>
      </div>
    </div>
    <div class="list" id="list"></div>
  </section>

  <section class="panel">
    <h2>数据管理 <span class="tag">导入导出与底稿</span></h2>
    <div class="dataops">
      <button class="btn btn-ghost" id="expJson">导出 JSON（含照片）</button>
      <button class="btn btn-ghost" id="expCsv">导出 CSV（汇总用）</button>
      <label class="btn btn-ghost" style="text-align:center;cursor:pointer">导入 JSON<input type="file" id="impJson" accept=".json,application/json" style="display:none"></label>
      <button class="btn btn-ghost" id="loadSeed">载入 55 条实采底稿</button>
      <button class="btn btn-danger" id="clearAll">清空全部</button>
    </div>
    <div class="counter">导出 JSON 用于备份与换设备续采；导出 CSV 字段与金山文档对齐，用于汇总提交。载入底稿按档口名称去重合并。</div>
  </section>

  <section class="panel">
    <h2>数据口径与边界</h2>
    <div class="note">
      <b>采集字段：</b>档口名称、楼层、方位（西/北/东/南）、类别、相对位置描述、营业状态、现场照片 —— 与 2026-11-16 学生实采口径一致。<br>
      <b>照片：</b>拍照后在浏览器本地压缩（最长边 640px，JPEG），不会上传到任何服务器。<br>
      <b>存储：</b>数据保存在当前浏览器的本地存储中，清浏览器数据会丢失，请定期导出 JSON 备份。<br>
      <b>尚未采集：</b>菜品价格、营业时间、评分数据 —— 本工具未设置相关字段，不做填充。<br>
      <b>底稿：</b>「载入 55 条实采底稿」来自 2026-11-16 金山文档实采数据（1F 21 / 2F 16 / 3F 18），其中 18 条带实拍照片，仅作采集起点，请现场核对更新。
    </div>
  </section>
</div>

<div class="toast" id="toast"></div>

<script>
const SEED = __SEED__;
const KEY = "dongyuan_collector_v1";
const DIRNAME={W:"西侧",N:"北侧",E:"东侧",S:"南侧"}, FLOORNAME={0:"1F",1:"2F",2:"3F"};
let records = load(), editing = null, photoData = null;
let flt={floor:"all",status:"all",q:""};

function load(){try{return JSON.parse(localStorage.getItem(KEY)||"[]")}catch(e){return []}}
function save(){
  try{localStorage.setItem(KEY,JSON.stringify(records));
    document.getElementById("stSaved").textContent="已保存 "+new Date().toLocaleTimeString("zh-CN",{hour:"2-digit",minute:"2-digit"});
  }catch(e){toast("保存失败：本地存储空间不足，请导出后清理照片");}
}
function toast(msg){const t=document.getElementById("toast");t.textContent=msg;t.classList.add("show");
  clearTimeout(t._t);t._t=setTimeout(()=>t.classList.remove("show"),2200)}
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
function badge(s){return s==="营业中"?"b-open":s==="歇业"?"b-closed":"b-vacant"}

function updateStats(){
  document.getElementById("stTotal").textContent=records.length;
  document.getElementById("stOpen").textContent=records.filter(x=>x.status==="营业中").length;
  document.getElementById("stPhoto").textContent=records.filter(x=>x.photo).length;
}

function renderList(){
  const q=flt.q.trim().toLowerCase();
  const rows=records.filter(x=>{
    if(flt.floor!=="all"&&x.floor!==+flt.floor)return false;
    if(flt.status!=="all"&&x.status!==flt.status)return false;
    if(q&&!(x.name.toLowerCase().includes(q)||(x.relative||"").toLowerCase().includes(q)))return false;
    return true;
  });
  document.getElementById("listCnt").textContent=rows.length+" 条";
  const el=document.getElementById("list");
  if(!rows.length){el.innerHTML='<div class="empty">没有符合条件的记录</div>';return}
  el.innerHTML=rows.map(x=>{
    const i=records.indexOf(x);
    return `<div class="rec">
      ${x.photo?`<img class="thumb" src="${x.photo}" alt="">`:`<div class="ph">◇</div>`}
      <div class="rinfo">
        <div class="rname">${esc(x.name)}<span class="badge ${badge(x.status)}">${esc(x.status)}</span>${editing===i?'<span class="badge b-edit">编辑中</span>':''}</div>
        <div class="rloc">${FLOORNAME[x.floor]} · ${DIRNAME[x.dir]} · ${esc(x.kind)} · ${esc(x.relative||"未填位置")}</div>
      </div>
      <button class="iconbtn" data-edit="${i}">编辑</button>
      <button class="iconbtn" data-del="${i}">删除</button>
    </div>`}).join("");
  el.querySelectorAll("[data-edit]").forEach(b=>b.onclick=()=>startEdit(+b.dataset.edit));
  el.querySelectorAll("[data-del]").forEach(b=>b.onclick=()=>{
    const i=+b.dataset.del;
    if(confirm("删除「"+records[i].name+"」？")){records.splice(i,1);save();updateStats();renderList();toast("已删除")}
  });
}

function resetForm(){
  editing=null;photoData=null;
  document.getElementById("form").reset();
  document.getElementById("photoPrev").src="";
  document.getElementById("photoPrev").classList.add("empty");
  document.getElementById("formMode").textContent="新增模式";
  document.getElementById("saveBtn").textContent="保存记录";
  document.getElementById("cancelEdit").style.display="none";
}
function startEdit(i){
  const x=records[i];editing=i;photoData=x.photo||null;
  document.getElementById("f_name").value=x.name;
  document.getElementById("f_floor").value=String(x.floor);
  document.getElementById("f_dir").value=x.dir;
  document.getElementById("f_kind").value=x.kind;
  document.getElementById("f_status").value=x.status;
  document.getElementById("f_relative").value=x.relative||"";
  const p=document.getElementById("photoPrev");
  if(photoData){p.src=photoData;p.classList.remove("empty")}else{p.src="";p.classList.add("empty")}
  document.getElementById("formMode").textContent="编辑模式";
  document.getElementById("saveBtn").textContent="更新记录";
  document.getElementById("cancelEdit").style.display="inline-block";
  window.scrollTo({top:0,behavior:"smooth"});
}

document.getElementById("form").onsubmit=e=>{
  e.preventDefault();
  const name=document.getElementById("f_name").value.trim();
  if(!name){toast("请填写档口名称");return}
  const rec={
    floor:+document.getElementById("f_floor").value,
    dir:document.getElementById("f_dir").value,
    name:name,
    kind:document.getElementById("f_kind").value,
    status:document.getElementById("f_status").value,
    relative:document.getElementById("f_relative").value.trim(),
    photo:photoData
  };
  if(editing!==null){records[editing]=rec;toast("已更新「"+name+"」")}
  else{records.push(rec);toast("已保存「"+name+"」")}
  save();updateStats();resetForm();renderList();
};
document.getElementById("cancelEdit").onclick=()=>{resetForm();toast("已取消编辑")};

document.getElementById("f_photo").onchange=e=>{
  const f=e.target.files[0];if(!f)return;
  const img=new Image();
  img.onload=()=>{
    const max=640,scale=Math.min(1,max/Math.max(img.width,img.height));
    const c=document.createElement("canvas");
    c.width=Math.round(img.width*scale);c.height=Math.round(img.height*scale);
    c.getContext("2d").drawImage(img,0,0,c.width,c.height);
    photoData=c.toDataURL("image/jpeg",0.7);
    const p=document.getElementById("photoPrev");p.src=photoData;p.classList.remove("empty");
    toast("照片已压缩到本地");
  };
  img.src=URL.createObjectURL(f);
  e.target.value="";
};
document.getElementById("clearPhoto").onclick=()=>{
  photoData=null;const p=document.getElementById("photoPrev");p.src="";p.classList.add("empty");
};

document.getElementById("q").oninput=e=>{flt.q=e.target.value;renderList()};
function bindSeg(id,key){
  document.getElementById(id).querySelectorAll("button").forEach(b=>b.onclick=()=>{
    document.getElementById(id).querySelectorAll("button").forEach(x=>x.classList.remove("on"));
    b.classList.add("on");flt[key]=b.dataset.v;renderList();
  });
}
bindSeg("fltFloor","floor");bindSeg("fltStatus","status");

function download(name,content,type){
  const blob=new Blob([content],{type:type});
  const a=document.createElement("a");a.href=URL.createObjectURL(blob);a.download=name;
  document.body.appendChild(a);a.click();a.remove();
  setTimeout(()=>URL.revokeObjectURL(a.href),1000);
}
document.getElementById("expJson").onclick=()=>{
  if(!records.length){toast("暂无记录可导出");return}
  download("东苑食堂采集数据_"+new Date().toISOString().slice(0,10)+".json",
    JSON.stringify(records,null,2),"application/json;charset=utf-8");
  toast("已导出 JSON");
};
document.getElementById("expCsv").onclick=()=>{
  if(!records.length){toast("暂无记录可导出");return}
  const head=["编号","档口名称","楼层","方位","类别","相对位置","营业状态","照片"];
  const q=s=>'"'+String(s==null?"":s).replace(/"/g,'""')+'"';
  const rows=records.map((x,i)=>[i+1,x.name,FLOORNAME[x.floor],DIRNAME[x.dir],x.kind,x.relative||"",x.status,x.photo?"有":"无"]
    .map(q).join(","));
  download("东苑食堂采集数据_"+new Date().toISOString().slice(0,10)+".csv",
    "\ufeff"+head.join(",")+"\n"+rows.join("\n"),"text/csv;charset=utf-8");
  toast("已导出 CSV，可直接汇总到在线表格");
};
document.getElementById("impJson").onchange=e=>{
  const f=e.target.files[0];if(!f)return;
  const r=new FileReader();
  r.onload=()=>{
    try{
      const arr=JSON.parse(r.result);
      if(!Array.isArray(arr))throw 0;
      let added=0;
      arr.forEach(x=>{
        if(!x||!x.name)return;
        const i=records.findIndex(y=>y.name===x.name);
        const rec={floor:+x.floor||0,dir:x.dir||"W",name:x.name,kind:x.kind||"档口",
          status:x.status||"营业中",relative:x.relative||"",photo:x.photo||null};
        if(i>=0)records[i]=rec;else{records.push(rec);added++}
      });
      save();updateStats();renderList();toast("导入完成，新增 "+added+" 条");
    }catch(err){toast("导入失败：文件格式不对")}
  };
  r.readAsText(f);e.target.value="";
};
document.getElementById("loadSeed").onclick=()=>{
  let added=0,updated=0;
  SEED.forEach(x=>{
    const i=records.findIndex(y=>y.name===x.name);
    if(i>=0){records[i]=x;updated++}
    else{records.push(x);added++}
  });
  save();updateStats();renderList();
  toast("底稿载入完成：新增 "+added+" 条，更新 "+updated+" 条");
};
document.getElementById("clearAll").onclick=()=>{
  if(!confirm("确定清空全部 "+records.length+" 条记录？此操作不可撤销，建议先导出 JSON 备份。"))return;
  records=[];save();updateStats();renderList();resetForm();toast("已清空");
};

updateStats();renderList();
</script>
</body></html>'''

html = TPL.replace("__SEED__", seed_json)
out = HERE / "index.html"
out.write_text(html, encoding="utf-8")
print("written:", out, len(html), "chars")
