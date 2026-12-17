"""Trilingual page for ARA 1070 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1070 — Road Monitor</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 85% -10%,rgba(212,245,66,.28),transparent),radial-gradient(760px 520px at -10% 110%,rgba(45,90,40,.55),transparent),#080d07;color:#f2f8e4}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(255,255,255,.16);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#e6f5c8;font-weight:700;cursor:pointer}
.pill button.on{background:#d4f542;color:#16240a}
h1{font-size:clamp(30px,5vw,54px);margin:18px 0 4px}.sub{color:#b9cfa0;max-width:740px;line-height:1.55}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:14px;margin:20px 0}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.13);border-radius:22px;padding:16px;backdrop-filter:blur(14px);min-width:0}
.kpi b{font-size:clamp(22px,3vw,32px);display:block;overflow-wrap:anywhere}.kpi span{color:#b9cfa0;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.grid{display:grid;grid-template-columns:1.5fr 1fr;gap:18px}@media(max-width:880px){.grid{grid-template-columns:1fr}}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:26px;padding:22px;backdrop-filter:blur(14px);min-width:0}
.stripe{position:relative;cursor:pointer;border-radius:16px;margin-top:12px;padding:14px 16px 20px;background:linear-gradient(180deg,#232a20,#141a12);border:1px solid rgba(255,255,255,.14);border-left:8px solid #d4f542;overflow:hidden}
.stripe::after{content:"";position:absolute;left:0;right:0;bottom:8px;height:4px;background:repeating-linear-gradient(90deg,#f8ffd8 0 34px,transparent 34px 62px);opacity:.75}
.stripe.sel{outline:2px solid #d4f542;outline-offset:2px}
.stripe .row{display:flex;flex-wrap:wrap;gap:6px 14px;justify-content:space-between;align-items:baseline}
.stripe strong{font-size:18px}.stripe .meta{color:#c4d8a8;font-size:13px}
.bar{height:10px;border-radius:999px;background:rgba(255,255,255,.12);margin-top:10px;overflow:hidden}
.bar i{display:block;height:100%;border-radius:999px}
.chip{display:inline-block;border-radius:999px;padding:3px 11px;font-size:12px;font-weight:800;color:#16240a}
.alert{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;justify-content:space-between;padding:11px 14px;border-radius:15px;background:rgba(255,255,255,.06);margin-top:9px}
.detail{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin-top:14px}
.detail div{background:rgba(255,255,255,.06);border-radius:15px;padding:11px 13px;min-width:0}
.detail span{display:block;color:#b9cfa0;font-size:11px;text-transform:uppercase;letter-spacing:.07em}
.detail b{font-size:19px;overflow-wrap:anywhere}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(255,255,255,.2);background:#0a1108;color:#f2f8e4;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:#d4f542;color:#16240a;cursor:pointer;margin-top:12px}
.note{color:#a9bf8f;font-size:14px;line-height:1.55;margin-top:16px}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1070</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="kpis">
<div class="kpi"><span data-i18n="segments"></span><b id="k-count">–</b></div>
<div class="kpi"><span data-i18n="totalkm"></span><b id="k-km">–</b></div>
<div class="kpi"><span data-i18n="weighted"></span><b id="k-sat">–</b></div>
<div class="kpi"><span data-i18n="worst"></span><b id="k-worst">–</b></div>
<div class="kpi"><span data-i18n="alerts"></span><b id="k-alerts">–</b></div></div>
<div class="grid">
<section class="card"><h2 data-i18n="stripes"></h2><div id="stripes"></div>
<p class="note" data-i18n="stripeshint"></p>
<h2 data-i18n="detail"></h2><div class="detail" id="detail"></div></section>
<section class="card"><h2 data-i18n="alertspanel"></h2><div id="alerts"></div></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Road Monitor",subtitle:"Road segment indicators and alerts on your machine only: flow saturation, pavement, incidents and speed, stripe by stripe.",stripes:"Road segments",stripeshint:"Click a road stripe to inspect the segment. The bar shows saturation (flow / capacity).",segments:"Segments",totalkm:"Total km",weighted:"Weighted saturation",worst:"Worst segment",alerts:"Alerts",alertspanel:"Alerts panel",noalerts:"No alerts for these segments.",detail:"Segment detail",flow:"Flow",capacity:"Capacity",saturation:"Saturation",pavement:"Pavement score",incidents:"Incidents",speed:"Avg speed",limit:"Speed limit",status:"Status",try:"Monitor your segments",tryhint:"Paste JSON like the example ({\\"segments\\":[...]}) and analyze locally.",analyze:"Analyze",limits:"Honest limits: a local monitor of indicators you provide, with fictional demo data. It does not replace the road authority, the Federal Highway Police (PRF), concessionaires or official traffic data. In an emergency, use official channels.",ok:"Monitor updated.",err:"Invalid JSON or segments.",status_free:"free",status_slow:"slow",status_congested:"congested",status_critical:"critical",alert_congestion:"Congestion",alert_poor_pavement:"Poor pavement",alert_incidents:"Incidents",alert_low_speed:"Very low speed",sev_low:"low",sev_medium:"medium",sev_high:"high",sev_critical:"critical",kmh:"km/h",vph:"veh/h"},
pt:{title:"Monitor de Estradas",subtitle:"Indicadores e alertas de trechos rodoviários só na sua máquina: saturação do fluxo, pavimento, incidentes e velocidade, faixa a faixa.",stripes:"Trechos rodoviários",stripeshint:"Clique numa faixa da estrada para inspecionar o trecho. A barra mostra a saturação (fluxo / capacidade).",segments:"Trechos",totalkm:"Km totais",weighted:"Saturação média ponderada",worst:"Pior trecho",alerts:"Alertas",alertspanel:"Painel de alertas",noalerts:"Sem alertas para estes trechos.",detail:"Detalhe do trecho",flow:"Fluxo",capacity:"Capacidade",saturation:"Saturação",pavement:"Nota do pavimento",incidents:"Incidentes",speed:"Velocidade média",limit:"Limite de velocidade",status:"Status",try:"Monitore seus trechos",tryhint:"Cole JSON como o exemplo ({\\"segments\\":[...]}) e analise localmente.",analyze:"Analisar",limits:"Limites honestos: monitor local dos indicadores que você fornece, com dados fictícios na demo. Não substitui o órgão rodoviário, a Polícia Rodoviária Federal (PRF), concessionárias nem dados oficiais de tráfego. Em emergência, use os canais oficiais.",ok:"Monitor atualizado.",err:"JSON ou trechos inválidos.",status_free:"livre",status_slow:"lento",status_congested:"congestionado",status_critical:"crítico",alert_congestion:"Congestionamento",alert_poor_pavement:"Pavimento ruim",alert_incidents:"Incidentes",alert_low_speed:"Velocidade muito baixa",sev_low:"baixa",sev_medium:"média",sev_high:"alta",sev_critical:"crítica",kmh:"km/h",vph:"veíc/h"},
es:{title:"Monitor de Carreteras",subtitle:"Indicadores y alertas de tramos viales solo en tu máquina: saturación del flujo, pavimento, incidentes y velocidad, franja a franja.",stripes:"Tramos viales",stripeshint:"Haz clic en una franja de la carretera para inspeccionar el tramo. La barra muestra la saturación (flujo / capacidad).",segments:"Tramos",totalkm:"Km totales",weighted:"Saturación media ponderada",worst:"Peor tramo",alerts:"Alertas",alertspanel:"Panel de alertas",noalerts:"Sin alertas para estos tramos.",detail:"Detalle del tramo",flow:"Flujo",capacity:"Capacidad",saturation:"Saturación",pavement:"Nota del pavimento",incidents:"Incidentes",speed:"Velocidad media",limit:"Límite de velocidad",status:"Estado",try:"Monitorea tus tramos",tryhint:"Pega JSON como el ejemplo ({\\"segments\\":[...]}) y analiza localmente.",analyze:"Analizar",limits:"Límites honestos: monitor local de los indicadores que aportas, con datos ficticios en la demo. No sustituye al organismo vial, la Policía Federal de Carreteras (PRF), las concesionarias ni los datos oficiales de tráfico. En una emergencia, usa los canales oficiales.",ok:"Monitor actualizado.",err:"JSON o tramos no válidos.",status_free:"libre",status_slow:"lento",status_congested:"congestionado",status_critical:"crítico",alert_congestion:"Congestión",alert_poor_pavement:"Pavimento en mal estado",alert_incidents:"Incidentes",alert_low_speed:"Velocidad muy baja",sev_low:"baja",sev_medium:"media",sev_high:"alta",sev_critical:"crítica",kmh:"km/h",vph:"veh/h"}};
let lang=localStorage.getItem("ara1070-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const COLORS={free:"#d4f542",slow:"#facc15",congested:"#fb923c",critical:"#f87171"};
const SEVC={low:"#d4f542",medium:"#facc15",high:"#fb923c",critical:"#f87171"};
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data,t=I18N[lang];
 document.getElementById("k-count").textContent=d.count;
 document.getElementById("k-km").textContent=d.total_km;
 document.getElementById("k-sat").textContent=d.weighted_saturation.toFixed(2);
 document.getElementById("k-worst").textContent=d.worst_segment;
 document.getElementById("k-alerts").textContent=d.alerts.length;
 document.getElementById("stripes").innerHTML=d.segments.map((s,i)=>
  '<div class="stripe'+(i===sel?" sel":"")+'" data-i="'+i+'" style="border-left-color:'+COLORS[s.status]+'">'
  +'<div class="row"><strong>'+esc(s.name)+'</strong><span class="chip" style="background:'+COLORS[s.status]+'">'+t["status_"+s.status]+'</span></div>'
  +'<div class="row meta"><span>km '+s.km_start+"–"+s.km_end+'</span><span>'+t.saturation+" "+s.saturation.toFixed(2)+'</span><span>'+s.avg_speed_kmh+"/"+s.speed_limit_kmh+" "+t.kmh+'</span><span>'+t.pavement+" "+s.pavement_score+'</span><span>'+t.incidents+" "+s.incidents+"</span></div>"
  +'<div class="bar"><i style="width:'+Math.min(100,s.saturation/1.4*100)+'%;background:'+COLORS[s.status]+'"></i></div></div>').join("");
 const s=d.segments[sel];
 const cells=[[t.status,t["status_"+s.status]],[t.flow,s.flow_vph+" "+t.vph],[t.capacity,s.capacity_vph+" "+t.vph],
  [t.saturation,s.saturation.toFixed(2)],[t.pavement,s.pavement_score+" / 100"],[t.incidents,s.incidents],
  [t.speed,s.avg_speed_kmh+" "+t.kmh],[t.limit,s.speed_limit_kmh+" "+t.kmh]];
 document.getElementById("detail").innerHTML=cells.map(c=>"<div><span>"+c[0]+"</span><b>"+esc(c[1])+"</b></div>").join("");
 document.getElementById("alerts").innerHTML=d.alerts.length?d.alerts.map(a=>
  '<div class="alert"><span><strong>'+t["alert_"+a.code]+"</strong> · "+esc(a.segment)+" · "+a.value+'</span>'
  +'<span class="chip" style="background:'+SEVC[a.severity]+'">'+t["sev_"+a.severity]+"</span></div>").join("")
  :'<p class="note">'+t.noalerts+"</p>";
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1070-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/monitor",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=0; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;apply();});
document.getElementById("input").value=JSON.stringify({segments:[{name:"North Gate",km_start:0,km_end:18,flow_vph:1800,capacity_vph:3200,pavement_score:88,incidents:0,avg_speed_kmh:92,speed_limit_kmh:100}]},null,2);
apply();
</script></body></html>
"""
