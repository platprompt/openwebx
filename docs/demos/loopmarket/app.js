const goods={'camera': ['Instant camera', 96, 'North Loop'], 'record': ['Midnight LP', 29, 'Track Nine'], 'chair': ['Linen armchair', 240, 'Studio Willow'], 'lamp': ['Reading lamp', 58, 'Studio Willow'], 'bike': ['City bicycle', 320, 'North Loop'], 'player': ['Record bundle', 65, 'Track Nine']}
const $=s=>document.querySelector(s), key='loopmarket.v1', view=$('main').dataset.view
let state
function get(){
 try{state=JSON.parse(localStorage.getItem(key))}catch{}
 if(!state||!['bag','saved','orders'].every(k=>Array.isArray(state[k]))) state={bag:[],saved:[],orders:[]}
}
const sum=items=>items.reduce((a,k)=>a+goods[k][1],0)
function toggle(list,k){if(list.includes(k))list.splice(list.indexOf(k),1);else list.push(k)}
function render(){
 $('#qty').textContent=state.bag.length
 if($('[data-add]')){
  const btn=$('[data-add]'),k=btn.dataset.add,held=state.orders.some(o=>['Reserved','Collected'].includes(o.stage)&&o.items.includes(k))
  btn.disabled=held
  btn.textContent=held?'Reserved in orders':state.bag.includes(k)?'Remove from bag':'Add to bag'
  $('[data-save]').textContent=state.saved.includes(k)?'Unsave':'Save'
 }
 if(view==='browse'||view==='saved'){
  let count=0
  for(const card of document.querySelectorAll('[data-card]')){
   card.hidden=view==='saved'&&!state.saved.includes(card.dataset.card)||!card.textContent.toLowerCase().includes($('input').value.toLowerCase().trim())||!!$('select').value&&card.dataset.cat!==$('select').value
   if(!card.hidden)count++
  }
  $('[role=status]').textContent=count?count+' listings':view==='saved'&&!state.saved.length?'Nothing saved yet. Open a listing to save it.':'Nothing found. Reset the filters.'
 }
 const el=$('#lines')
 if(!el)return
 el.replaceChildren()
 function text(tag,s){const node=document.createElement(tag);node.textContent=s;el.append(node);return node}
 function link(label,to){const a=text('a',label);a.href='../'+to+'/';a.className='btn'}
 function button(label,fn){const b=text('button',label);b.onclick=()=>change(fn)}
 if(view==='orders'){
  if(!state.orders.length)text('p','You have no pickups yet.')
  const selected=state.orders.find(o=>location.hash==='#pickup-'+o.code)
  el.hidden=false
  if(selected){
   const all=text('a','← All pickups')
   all.href='#orders'
   all.className='receipt-link'
  }
  for(const o of selected?[selected]:state.orders){
   text('h2','LM-'+o.code+' · '+o.stage)
   if(!selected){
    const receipt=text('a','View pickup details →')
    receipt.href='#pickup-'+o.code
    receipt.className='receipt-link'
   }else{
    const notes={Reserved:'Check the listed condition before collecting. Use Change time to switch Saturday windows.',Collected:'You can return all pieces together from this demo receipt.',Cancelled:'This pickup is closed. You can add these pieces to the bag again.',Returned:'The items are available in the market again. No money changed hands.'}
    text('p',notes[o.stage])
   }
   text('p',o.slot+' / Main desk')
   for(const k of o.items)text('p',goods[k][0]+' · '+goods[k][2]+' · $'+goods[k][1])
   text('b','Total $'+sum(o.items))
   text('div','')
   if(o.stage==='Reserved'){
    button('Change time',()=>o.slot=o.slot==='Saturday morning'?'Saturday afternoon':'Saturday morning')
    button('Mark collected',()=>o.stage='Collected')
    button('Cancel pickup',()=>o.stage='Cancelled')
   }else if(o.stage==='Collected')button('Return order',()=>o.stage='Returned')
  }
  return
 }
 if(!state.bag.length){text('p','Your bag is empty.');return}
 for(const k of state.bag){
  const row=text('div',goods[k][0]+' · '+goods[k][2]+' · $'+goods[k][1])
  row.className='line'
  if(view==='basket'){const b=document.createElement('button');b.textContent='Remove';b.onclick=()=>change(()=>toggle(state.bag,k));row.append(b)}
 }
 text('h2','Total $'+sum(state.bag))
 if(view==='basket')link('Choose pickup →','checkout')
 else{
  const pick=text('select','')
  pick.setAttribute('aria-label','Pickup slot')
  for(const s of ['Saturday morning','Saturday afternoon'])pick.add(new Option(s,s))
  const submit=text('button','Confirm demo pickup')
  submit.onclick=()=>{
   const slot=pick.value
   if(change(()=>{state.orders.unshift({code:101+state.orders.length,slot,items:state.bag,stage:'Reserved'});state.bag=[]}))location.href='../orders/'
  }
  link('Edit bag','basket')
 }
}
function change(fn){
 const before=JSON.stringify(state)
 try{
  const current=localStorage.getItem(key)
  if(current&&current!==before){get();render();$('[role=status]').textContent='The order changed in another tab. Check it again.';return false}
  fn();localStorage.setItem(key,JSON.stringify(state));render();return true
 }catch{state=JSON.parse(before);$('[role=status]').textContent='Save failed. Enable local storage and try again.';return false}
}
if($('[data-add]')){
 $('[data-add]').onclick=e=>change(()=>toggle(state.bag,e.target.dataset.add))
 $('[data-save]').onclick=e=>change(()=>toggle(state.saved,e.target.dataset.save))
}
if($('#reset')){
 $('select').onchange=$('input').oninput=render
 $('#reset').onclick=()=>{$('select').value=$('input').value='';render()}
}
addEventListener('pageshow',()=>{get();render()})
get();render()

if(view==='orders')addEventListener('hashchange',()=>{render();scrollTo(0,0)})
