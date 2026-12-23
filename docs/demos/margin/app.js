const el=id=>document.getElementById(id), note=document.querySelector('[role=status]')
let records=[],active=null,dirty=false
try{records=JSON.parse(localStorage.getItem('margin.v1'))||[];el('count').value=localStorage.getItem('margin.length')||'2'}catch{note.textContent='Storage unavailable. Use Download text to keep your work.'}
const samples=['The notebooks arrive on Monday. Ask the printer for a paper proof. Photograph the covers by Thursday.','The upper trail reopened today. A new bridge crosses the creek. Check the new signs before the weekend.','We reviewed the onboarding screens. Test mobile layouts first. Collect feedback from three readers.']
function display(){
 const page=location.hash.slice(1)
 for(const id of ['editor','help','settings'])el(id).hidden=id==='editor'?['help','settings'].includes(page):page!==id
 if(page==='history')el('history').scrollIntoView()
}
function historyList(){
 el('history').replaceChildren()
 for(const record of records){
  const btn=document.createElement('button')
  btn.textContent=record.source.slice(0,24)+' · v'+record.versions.length
  btn.onclick=()=>{
   if(!allow())return
   active=record.id;dirty=false;el('source').value=record.source;el('format').value=record.mode
   el('output').value=record.versions.at(-1);el('result').hidden=false;el('previous').hidden=true
   note.textContent='Restored version '+record.versions.length
   location.hash='editor'
  }
  el('history').append(btn)
 }
}
function allow(){return !dirty||confirm('Discard unsaved changes?')}
function start(text){
 if(!allow())return
 active=null;dirty=!!text;el('source').value=text;el('output').value=''
 el('result').hidden=true;el('previous').hidden=true;note.textContent=''
 location.hash='editor';el('source').focus()
}
el('new').onclick=()=>start('')
el('count').onchange=()=>{try{localStorage.setItem('margin.length',el('count').value)}catch{note.textContent='Preference is temporary.'}}
document.querySelectorAll('#samples button').forEach((b,i)=>b.onclick=()=>start(samples[i]))
el('source').oninput=el('format').onchange=()=>{dirty=true;el('result').hidden=true}
el('output').oninput=()=>dirty=true
el('run').onclick=()=>{
 const text=el('source').value.trim()
 if(!text){note.textContent='Add notes or choose a sample first.';el('source').focus();return}
 const parts=text.split(/(?<=[.!?])\s+|\n+/)
 const mode=el('format').value
 el('output').value=mode==='Short summary'?parts.slice(0,Number(el('count').value)).join(' '):parts.map((s,i)=>(mode==='Outline'?(i+1)+'. ':'[ ] ')+s).join('\n')
 dirty=true;el('previous').hidden=true;el('result').hidden=false;el('output').focus();note.textContent='Local draft prepared. Review before saving.'
}
el('save').onclick=()=>{
 const text=el('output').value.trim()
 if(!text){note.textContent='The draft is empty.';return}
 const id=active||Date.now(),old=records.find(r=>r.id===id)
 const record={id,source:el('source').value,mode:el('format').value,versions:[...(old?.versions||[]),text]}
 const updated=[record,...records.filter(r=>r.id!==id)]
 try{localStorage.setItem('margin.v1',JSON.stringify(updated))}catch{note.textContent='Save failed. Download a local copy.';return}
 active=id;records=updated;dirty=false;historyList();note.textContent='Saved version '+record.versions.length
}
el('compare').onclick=()=>{
 const prev=records.find(r=>r.id===active)?.versions.at(dirty?-1:-2)
 el('previous').textContent=prev||'Save a version and make another edit to compare.'
 el('previous').hidden=false
}
el('download').onclick=()=>{
 const a=document.createElement('a');a.href='data:text/plain;charset=utf-8,'+encodeURIComponent(el('output').value)
 a.download='margin.txt';a.click()
}
addEventListener('hashchange',display)
historyList();display()
