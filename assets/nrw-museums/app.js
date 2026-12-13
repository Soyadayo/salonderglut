import {readState,writeState,searchRecords,verified,safeURL,TYPES,GENRES} from './core.mjs';
const dictionaries=await fetch(new URL('./strings.json'+new URL(import.meta.url).search,import.meta.url)).then(r=>{if(!r.ok)throw Error('Dictionary unavailable');return r.json();});
const lang=document.documentElement.lang,t=dictionaries[lang];
const root=document.querySelector('[data-nrw]');
const detail=document.querySelector('[data-detail]');
function updateLanguages(query){
  document.querySelectorAll('.lang a').forEach(a=>{const url=new URL(a.href);url.search=query;a.href=url.href;});
}
if(detail){
  const query=location.search;updateLanguages(query);
  document.querySelector('.nrw-back').href+=''+query;
  const share=document.querySelector('#nrw-share');share.hidden=false;
  share.addEventListener('click',async()=>{
    try {if(navigator.share)await navigator.share({title:document.title,url:location.href});else{await navigator.clipboard.writeText(location.href);document.querySelector('#nrw-share-status').textContent=t.copied;}}
    catch(e){if(e.name!=='AbortError')document.querySelector('#nrw-share-status').textContent=t.copyError;}
  });
}
if(root){
  try{
    const response=await fetch(root.dataset.source);if(!response.ok)throw Error('Data unavailable');
    const records=await response.json(),ids=records.map(r=>r.id);
    let state=readState(location.search,ids),localMap=null,mapLoading=null;
    const $=s=>root.querySelector(s),dialog=$('#nrw-dialog'),form=$('#nrw-filter-form');
    const cards=new Map([...root.querySelectorAll('.nrw-card')].map(el=>[el.dataset.id,el]));
    $('.nrw-controls').hidden=false;
    root.querySelectorAll('.nrw-select').forEach(b=>b.hidden=false);
    const setURL=(replace=false)=>{
      const q=writeState(state),url=location.pathname+(q?'?'+q:'');
      if(url!==location.pathname+location.search)history[replace?'replaceState':'pushState'](null,'',url);
      updateLanguages(q);
    };
    async function ensureMap(){
      if(localMap)return localMap;
      if(!mapLoading)mapLoading=import('./map.mjs'+new URL(import.meta.url).search).then(({LocalMap})=>localMap=new LocalMap($('#nrw-map-canvas'),id=>select(id,true),t)).catch(()=>{$('#nrw-map-status').textContent=t.mapError;return null;});
      return mapLoading;
    }
    function preview(){
      const box=$('#nrw-preview'),r=records.find(r=>r.id===state.selected);
      box.replaceChildren();box.hidden=!r;if(!r)return;
      cards.get(r.id)?.append(box);
      const title=document.createElement('h2');title.textContent=r.name;
      const info=document.createElement('p');info.textContent=r.city;
      const desc=document.createElement('p');desc.textContent=r['description_'+lang]||r.description_ja;
      if(!r['description_'+lang])desc.lang='ja';
      const link=document.createElement('a');link.textContent=t.details;link.href=`places/${r.id}/?${writeState(state)}`;
      const close=document.createElement('button');close.textContent=t.close;close.addEventListener('click',()=>{select(null);cards.get(r.id)?.querySelector('.nrw-select').focus();});
      box.append(title,info,desc,link,close);
      for(const [key,label] of [['website_url','official'],['maps_url','maps'],['wikipedia_url','wiki']]){
        const url=safeURL(r[key]);if(!url)continue;
        const a=document.createElement('a');a.textContent=`${t[label]} (${t.external})`;a.href=url;a.rel='noreferrer';box.append(a);
      }
    }
    function select(id,fromMap=false){
      state.selected=id;
      if(fromMap&&!matchMedia('(min-width: 1024px)').matches)state.view='list';
      setURL();render();
      if(id&&fromMap){const c=cards.get(id);c?.scrollIntoView({block:'nearest',behavior:'instant'});c?.querySelector('a').focus({preventScroll:true});}
      else if(id)localMap?.select(id);
    }
    function render(){
      const focused=document.activeElement;
      const rows=searchRecords(records,state),matching=new Set(rows.map(r=>r.id));
      $('#nrw-search').value=state.q;
      const active=$('#nrw-active-filters');active.replaceChildren();
      const addChip=(label,remove)=>{
        const button=document.createElement('button');button.textContent=label+' ×';button.setAttribute('aria-label',`${t.removeFilter}: ${label}`);
        button.addEventListener('click',()=>{remove();state.selected=null;setURL();render();$('#nrw-filters').focus();});active.append(button);
      };
      for(const key of ['region','type','genre'])for(const value of state[key]){
        const label=key==='type'?t.types[TYPES.indexOf(value)]:key==='genre'?(value==='unknown'?t.unknown:t.genres[GENRES.indexOf(value)]):value;
        addChip(label,()=>state[key]=state[key].filter(v=>v!==value));
      }
      if(state.ruhr)addChip('RuhrKunstMuseen',()=>state.ruhr=false);
      if(state.bbox)addChip(t.extent,()=>{state.bbox=null;localMap?.zoom('home');});
      const filterCount=state.region.length+state.type.length+state.genre.length+Number(state.ruhr)+Number(!!state.bbox);
      $('#nrw-filter-count').textContent=String(filterCount);$('#nrw-filter-count').hidden=filterCount===0;
      root.querySelectorAll('[data-city]').forEach(b=>b.setAttribute('aria-pressed',String(state.q===b.dataset.city)));
      for(const [id,card]of cards){card.hidden=!matching.has(id);card.classList.toggle('is-selected',id===state.selected);card.querySelector('.nrw-select').setAttribute('aria-pressed',String(id===state.selected));const link=card.querySelector('.nrw-detail-link');link.href=`places/${id}/?${writeState({...state,selected:id})}`;}
      const fragment=document.createDocumentFragment();for(const r of rows)fragment.append(cards.get(r.id));$('#nrw-results').prepend(fragment);
      $('#nrw-count').textContent=`${rows.length} ${t.results} · ${rows.filter(verified).length} ${t.mapped}`;
      $('#nrw-empty').hidden=rows.length!==0;
      $('.nrw-layout').dataset.view=state.view;
      root.querySelectorAll('button[data-view]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.view===state.view)));
      const mapVisible=state.view==='map'||matchMedia('(min-width: 1024px)').matches;
      $('.nrw-map').hidden=!mapVisible;
      if(mapVisible)ensureMap().then(map=>{
        if(!map)return;
        const current=searchRecords(records,state).filter(verified);
        $('#nrw-map-status').textContent=current.length?`${current.length} ${t.mapped}`:t.noCoordinates;
        map.update(current,state.selected,{fit:!state.bbox});
      });
      preview();updateLanguages(writeState(state));
      if(focused instanceof HTMLElement && focused!==document.body && focused.isConnected && focused.getClientRects().length)focused.focus({preventScroll:true});
    }
    $('#nrw-search').addEventListener('input',e=>{state.q=e.target.value;state.selected=null;setURL();render();});
    root.querySelectorAll('[data-city]').forEach(b=>b.addEventListener('click',()=>{state.q=state.q===b.dataset.city?'':b.dataset.city;state.selected=null;setURL();render();}));
    $('#nrw-reset').addEventListener('click',()=>{state=readState('',ids);localMap?.zoom('home');setURL();render();$('#nrw-search').focus();});
    $('#nrw-filters').addEventListener('click',()=>{
      form.querySelectorAll('input').forEach(i=>i.checked=i.name==='ruhr'?state.ruhr:state[i.name].includes(i.value));
      dialog.returnValue='cancel';dialog.showModal();
    });
    $('#nrw-filter-reset').addEventListener('click',()=>form.querySelectorAll('input').forEach(i=>i.checked=false));
    dialog.addEventListener('close',()=>{
      if(dialog.returnValue==='apply'){
        const data=new FormData(form);for(const k of ['region','type','genre'])state[k]=data.getAll(k);
        state.ruhr=data.get('ruhr')==='1';state.selected=null;setURL();render();
      }
      $('#nrw-filters').focus();
    });
    root.querySelectorAll('button[data-view]').forEach(b=>b.addEventListener('click',()=>{state.view=b.dataset.view;setURL();render();}));
    root.querySelectorAll('.nrw-select').forEach(b=>b.addEventListener('click',()=>select(b.dataset.select)));
    for(const [id,card] of cards){card.addEventListener('pointerenter',()=>localMap?.highlight(id));card.addEventListener('pointerleave',()=>localMap?.highlight(null));}
    root.querySelectorAll('[data-zoom]').forEach(b=>b.addEventListener('click',()=>localMap?.zoom(b.dataset.zoom)));
    $('#nrw-extent').addEventListener('click',()=>{if(localMap){state.bbox=[...localMap.bounds];state.selected=null;setURL();render();}});
    $('#nrw-extent-reset').addEventListener('click',()=>{state.bbox=null;localMap?.zoom('home');setURL();render();});
    addEventListener('popstate',()=>{state=readState(location.search,ids);if(localMap)localMap.bounds=state.bbox?[...state.bbox]:[5.7,50.2,9.6,52.65];render();});
    matchMedia('(min-width: 1024px)').addEventListener('change',render);
    setURL(true);render();
    if(state.bbox)ensureMap().then(map=>{if(map){map.bounds=[...state.bbox];map.draw();}});
  }catch(error){
    // The full server-rendered directory remains usable on failed enhancement.
    console.error('NRW enhancement unavailable',error);
    root.querySelector('.nrw-controls').hidden=true;
    root.querySelectorAll('.nrw-card').forEach(c=>c.hidden=false);
  }
}
