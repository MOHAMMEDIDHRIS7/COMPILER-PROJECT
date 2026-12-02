const $ = id => document.getElementById(id);
let latestErrors = [], latestCorrection = "";
const samples = {
 python: `def greet(name)\n    print("Hello", name)\n\ngreet("Student")`,
 java: `public class Main {\n    public static void main(String[] args) {\n        int number = 10\n        System.out.println(number);\n    }\n}`,
 c: `#include <stdio.h>\nint main(void) {\n    int number = 10\n    printf("%d\\\\n", number);\n    return 0;\n}`
};
function language(){return $("language").value}
function code(){return $("code").value}
function show(id, html){$(id).innerHTML=html}
async function post(url, body){
 const res=await fetch(url,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
 const data=await res.json(); if(!res.ok) throw new Error(data.message||"Request failed"); return data;
}
$("sampleBtn").onclick=()=>{$("code").value=samples[language()];resetResults()};
$("clearBtn").onclick=()=>{$("code").value="";resetResults()};
$("language").onchange=resetResults;
function resetResults(){latestErrors=[];latestCorrection="";show("detection","No analysis performed yet.");show("correction","Correction suggestions will appear here.");show("validation","Validation results will appear here.");$("correctBtn").disabled=true;$("validateBtn").disabled=true;$("applyBtn").disabled=true}
$("detectBtn").onclick=async()=>{
 show("detection","Analyzing source code...");
 try{
  const d=await post("/analyze",{code:code(),language:language()});latestErrors=d.errors||[];
  if(!d.has_errors) show("detection",`<div class="success"><b>✓ ${d.summary}</b></div>`);
  else show("detection",`<div class="error"><b>${d.summary}</b></div>`+latestErrors.map(e=>`<div class="error"><b>${e.type}</b> · Line ${e.line}<br>${escapeHtml(e.message)}${e.detail?`<br><small>${escapeHtml(e.detail)}</small>`:""}</div>`).join(""));
  $("correctBtn").disabled=false;$("validateBtn").disabled=false;
 }catch(e){show("detection",`<div class="error">${escapeHtml(e.message)}</div>`)}
};
$("correctBtn").onclick=async()=>{
 show("correction","Preparing correction...");
 try{
  const d=await post("/correct",{code:code(),language:language(),errors:latestErrors});latestCorrection=d.corrected_code;
  show("correction",`<p>${escapeHtml(d.explanation)}</p><div class="codebox">${escapeHtml(latestCorrection)}</div>`);
  $("applyBtn").disabled=latestCorrection===code();
 }catch(e){show("correction",`<div class="error">${escapeHtml(e.message)}</div>`)}
};
$("applyBtn").onclick=()=>{$("code").value=latestCorrection;$("validateBtn").disabled=false};
$("validateBtn").onclick=async()=>{
 show("validation","Checking validation status...");
 try{
  const d=await post("/validate",{code:code(),language:language()});
  const c=d.compilation||{}, x=d.execution||{};
  show("validation",`<div class="${c.status==="SUCCESS"||c.status==="NOT APPLICABLE"?"success":"error"}"><b>Compilation: ${c.status||"—"}</b></div>
  <div class="${x.status==="SUCCESS"?"success":"error"}"><b>Execution: ${x.status||"—"}</b></div>
  <p><b>Program output</b></p><div class="codebox">${escapeHtml(x.stdout||"(No standard output)")}</div>
  ${x.stderr||c.stderr?`<p><b>Diagnostics</b></p><div class="codebox">${escapeHtml(x.stderr||c.stderr)}</div>`:""}`);
 }catch(e){show("validation",`<div class="error">${escapeHtml(e.message)}</div>`)}
};
function escapeHtml(s){return String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]))}
$("code").value=samples.python;
