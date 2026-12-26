const get=s=>document.querySelector(s), mode=get('main').dataset.mode
const msg=get('[role=status]'),search=get('input[type=search]'),btn=get('[data-save]')
function load(key){try{return JSON.parse(localStorage.getItem('courier.'+key))||[]}catch{return []}}
function store(key,value){try{localStorage.setItem('courier.'+key,JSON.stringify(value));return true}catch{msg.textContent='Storage is unavailable. Enable local storage to save changes.';return false}}
const sectionNav=document.querySelector('nav[aria-label="Sections"]')
for(const link of sectionNav.querySelectorAll('a')){
 if(link.pathname===location.pathname)link.setAttribute('aria-current','page')
}
if(search){
 const clear=document.createElement('button')
 clear.textContent='Clear search'
 clear.type='button'
 clear.id='clear-search'
 clear.onclick=()=>{search.value='';show();search.focus()}
 search.after(clear)
}
function show(){
 const saved=load('saved'),cats=load('cats')
 if(btn){const on=saved.includes(btn.dataset.save);btn.textContent=on?'Remove bookmark':'Save story';btn.setAttribute('aria-pressed',String(on))}
 if(!mode)return
 let count=0
 for(const el of document.querySelectorAll('[data-story]')){
  el.hidden=mode==='saved'&&!saved.includes(el.dataset.story)||mode==='digest'&&cats.length&&!cats.includes(el.dataset.cat)||!!search&&!el.textContent.toLowerCase().includes(search.value.trim().toLowerCase())
  if(!el.hidden)count++
 }
 if(search)get('#clear-search').hidden=!search.value
 msg.textContent=count?count+' stories in this view':mode==='saved'&&!saved.length?'No bookmarks yet. Save a story from its article page.':'No matches. Try another topic.'
 if(!count){
  const browse=document.createElement('a')
  browse.href='../city/'
  browse.textContent='Browse City →'
  msg.append(' ',browse)
 }
}
if(btn)btn.onclick=()=>{
 const list=new Set(load('saved')),key=btn.dataset.save
 if(!list.delete(key))list.add(key)
 if(store('saved',[...list]))show()
}
if(search)search.oninput=show
if(mode==='digest'){
 const boxes=[...document.querySelectorAll('input[type=checkbox]')]
 const hint=document.createElement('p')
 hint.className='digest-hint'
 hint.textContent='Leave every section unchecked to see the full edition.'
 get('form').after(hint)
 boxes.forEach(el=>el.checked=load('cats').includes(el.value))
 get('form').onsubmit=e=>{e.preventDefault();if(store('cats',boxes.filter(el=>el.checked).map(el=>el.value)))show()}
}
addEventListener('pageshow',show)
show()
