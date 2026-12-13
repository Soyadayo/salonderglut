export const TYPES=['museum','kunstverein','kunsthalle','off_space','artist_house','private_collection','sculpture_park','other','unknown'];
export const GENRES=['contemporary','modern','historical','painting','sculpture','photography','media','craft_ceramics','design','religious','non_european','ancient','unknown'];
export const REGIONS=['Düsseldorf','Köln','Arnsberg','Münster','Detmold'];
export function normalize(value='') {
  return value.normalize('NFKC').toLowerCase().replace(/ä/g,'ae').replace(/ö/g,'oe').replace(/ü/g,'ue').replace(/ß/g,'ss').normalize('NFD').replace(/\p{M}/gu,'');
}
export function verified(r) {
  return r.coordinate_status==='verified' && Number.isFinite(r.latitude) && Number.isFinite(r.longitude) && Math.abs(r.latitude)<=90 && Math.abs(r.longitude)<=180 && !!r.coordinate_source && !!r.coordinate_checked_at;
}
export function readState(search,ids) {
  const p=new URLSearchParams(search), picks=(k,valid)=>[...new Set(p.getAll(k).flatMap(v=>v.split(',')).filter(v=>valid.includes(v)))];
  const raw=p.get('bbox'), b=raw?.split(',').map(Number);
  const bbox=b?.length===4 && raw.split(',').every(v=>v.trim()!=='') && b.every(Number.isFinite) && b[0]>=-180 && b[2]<=180 && b[1]>=-90 && b[3]<=90 && b[0]<b[2] && b[1]<b[3] ? b:null;
  return {q:p.get('q')||'',region:picks('region',REGIONS),type:picks('type',TYPES),genre:picks('genre',GENRES),ruhr:p.get('ruhr')==='1',view:p.get('view')==='map'?'map':'list',selected:ids.includes(p.get('selected'))?p.get('selected'):null,bbox};
}
export function writeState(s) {
  const p=new URLSearchParams();
  if(s.q)p.set('q',s.q);
  for(const k of ['region','type','genre'])for(const v of s[k])p.append(k,v);
  if(s.ruhr)p.set('ruhr','1');
  if(s.view==='map')p.set('view','map');
  if(s.selected)p.set('selected',s.selected);
  if(s.bbox)p.set('bbox',s.bbox.join(','));
  return p.toString();
}
export function searchRecords(records,s) {
  const terms=normalize(s.q).split(/\s+/).filter(Boolean);
  return records.filter(r=>{
    const text=normalize([r.name,r.city,r.region,r.source_type,r.facility_type,...r.genres,r.description_ja,r.description_de,r.description_en].filter(Boolean).join(' '));
    return terms.every(t=>text.includes(t)) && (!s.region.length||s.region.includes(r.region)) && (!s.type.length||s.type.includes(r.facility_type)) && (!s.genre.length||(r.genres.length?r.genres.some(g=>s.genre.includes(g)):s.genre.includes('unknown'))) && (!s.ruhr||r.ruhr_member===true) && (!s.bbox||(verified(r)&&r.longitude>=s.bbox[0]&&r.latitude>=s.bbox[1]&&r.longitude<=s.bbox[2]&&r.latitude<=s.bbox[3]));
  }).sort((a,b)=>a.name.localeCompare(b.name,'de')||a.id.localeCompare(b.id));
}
export function clusters(records,bounds,width=600,height=440) {
  const groups=[];
  for(const r of records.filter(verified)) {
    const x=(r.longitude-bounds[0])/(bounds[2]-bounds[0])*width;
    const y=(bounds[3]-r.latitude)/(bounds[3]-bounds[1])*height;
    if(x<0||x>width||y<0||y>height)continue;
    groups.push([{r,x,y}]);
  }
  // Merge nearby hit areas, including points on opposite grid-cell edges.
  let changed=true;
  while(changed){
    changed=false;
    outer:for(let i=0;i<groups.length;i++)for(let j=i+1;j<groups.length;j++){
      const center=g=>[g.reduce((n,v)=>n+v.x,0)/g.length,g.reduce((n,v)=>n+v.y,0)/g.length];
      const a=center(groups[i]),b=center(groups[j]);
      if(Math.abs(a[0]-b[0])<52&&Math.abs(a[1]-b[1])<52){groups[i].push(...groups[j]);groups.splice(j,1);changed=true;break outer;}
    }
  }
  return groups.map(g=>({records:g.map(v=>v.r),x:g.reduce((a,v)=>a+v.x,0)/g.length,y:g.reduce((a,v)=>a+v.y,0)/g.length}));
}
export function safeURL(value) {
  try { const u=new URL(value);return ['http:','https:'].includes(u.protocol)&&!u.username&&!u.password?u.href:null; } catch{return null;}
}
