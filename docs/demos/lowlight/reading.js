const key='lowlight.saved.v1', query=document.querySelector('[type=search]'), notice=document.querySelector('#notice')
let saved=new Set(), temporary=false
try { saved=new Set(JSON.parse(localStorage.getItem(key)||'[]')) } catch { temporary=true }
const sheet=document.querySelector('article .read')
if(sheet){
 const tools=sheet.querySelector('.tools')
 const size=document.createElement('button')
 size.textContent='Larger type'
 function setType(large){
  document.body.classList.toggle('large-type',large)
  size.setAttribute('aria-pressed',String(large))
 }
 setType(false)
 try{setType(localStorage.getItem('lowlight.large')==='yes')}catch{}
 size.onclick=()=>{
  const large=!document.body.classList.contains('large-type')
  setType(large)
  try{localStorage.setItem('lowlight.large',large?'yes':'no')}catch{}
 }
 tools.append(size)
}
function refresh(){
 const onlySaved=document.querySelector('main').dataset.mode==='saved'
 let count=0
 for(const card of document.querySelectorAll('[data-story]')){
  const text=card.querySelector('a').textContent.toLowerCase()
  card.hidden=(onlySaved&&!saved.has(card.dataset.story))||!text.includes(query?.value.trim().toLowerCase()||'')
  if(!card.hidden) count++
 }
 for(const btn of document.querySelectorAll('[data-save]')){
  const selected=saved.has(btn.dataset.save)
  btn.setAttribute('aria-pressed',String(selected))
  btn.textContent=selected?'Remove from list':'Save story'
  btn.setAttribute('aria-label',btn.textContent+' · '+(btn.closest('article')?.querySelector('h3,h1')?.textContent||''))
 }
 if(notice) notice.textContent=temporary?'Storage unavailable. Changes last only on this page.':count||!query?'':onlySaved&&!saved.size?'Your list is empty. Open the current issue to save a story.':'No matching stories. Clear the search to start again.'
 if(notice&&query&&!count){
  const recover=document.createElement(onlySaved&&!saved.size?'a':'button')
  if(onlySaved&&!saved.size){
   recover.textContent='Browse the archive →'
   recover.href='../archive/'
  }else{
   recover.textContent='Clear search'
   recover.onclick=()=>{query.value='';refresh();query.focus()}
  }
  notice.append(recover)
 }
}
for(const btn of document.querySelectorAll('[data-save]')) btn.onclick=()=>{
 const id=btn.dataset.save
 if(saved.has(id)) saved.delete(id)
 else saved.add(id)
 try{ localStorage.setItem(key,JSON.stringify([...saved])) }catch{ temporary=true }
 refresh()
}
query?.addEventListener('input',refresh)
addEventListener('pageshow',()=>{if(!temporary){try{saved=new Set(JSON.parse(localStorage.getItem(key)||'[]'))}catch{temporary=true}}refresh()})
refresh()
