const get=s=>document.querySelector(s), mode=get('main').dataset.mode
const msg=get('[role=status]'),search=get('input[type=search]'),btn=get('[data-save]')
function load(key){try{return JSON.parse(localStorage.getItem('courier.'+key))||[]}catch{return []}}
function store(key,value){try{localStorage.setItem('courier.'+key,JSON.stringify(value));return true}catch{msg.textContent='Storage is unavailable. Enable local storage to save changes.';return false}}
function show(){
 const saved=load('saved'),cats=load('cats')
 if(btn){const on=saved.includes(btn.dataset.save);btn.textContent=on?'Remove bookmark':'Save story';btn.setAttribute('aria-pressed',String(on))}
 if(!mode)return
 let count=0
 for(const el of document.querySelectorAll('[data-story]')){
  el.hidden=mode==='saved'&&!saved.includes(el.dataset.story)||mode==='digest'&&cats.length&&!cats.includes(el.dataset.cat)||!!search&&!el.textContent.toLowerCase().includes(search.value.trim().toLowerCase())
  if(!el.hidden)count++
 }
 msg.textContent=count?count+' stories in this view':mode==='saved'&&!saved.length?'No bookmarks yet. Save a story from its article page.':'No matches. Try another topic.'
}
if(btn)btn.onclick=()=>{
 const list=new Set(load('saved')),key=btn.dataset.save
 if(!list.delete(key))list.add(key)
 if(store('saved',[...list]))show()
}
if(search)search.oninput=show
if(mode==='digest'){
 const boxes=[...document.querySelectorAll('input')]
 boxes.forEach(el=>el.checked=load('cats').includes(el.value))
 get('form').onsubmit=e=>{e.preventDefault();if(store('cats',boxes.filter(el=>el.checked).map(el=>el.value)))show()}
}
addEventListener('pageshow',show)
show()
