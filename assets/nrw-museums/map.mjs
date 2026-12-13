import {clusters} from './core.mjs';
const HOME=[5.7,50.2,9.6,52.65];
// Reuses the site's hand-drawn schematic outline; not survey or navigation data.
const BORDER=[[6.99,52.24],[7.55,52.42],[8.30,52.45],[8.70,52.53],[9,52.4],[9.17,52.12],[9.46,51.65],[9.15,51.45],[8.7,51.22],[8.47,51],[8.25,50.86],[8.05,50.7],[7.65,50.78],[7.25,50.6],[6.9,50.38],[6.4,50.32],[6.25,50.55],[6.02,50.75],[5.87,51.05],[6.17,51.35],[6.05,51.62],[5.95,51.8],[6.4,51.86],[6.83,51.97]];
export class LocalMap {
  constructor(container,onSelect,strings) {
    this.el=container;this.onSelect=onSelect;this.t=strings;this.bounds=[...HOME];this.records=[];
    this.el.tabIndex=0;this.el.setAttribute('role','group');
    this.el.addEventListener('keydown',e=>{
      const direction={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,1],ArrowDown:[0,-1]}[e.key];
      if(direction && e.target===this.el){e.preventDefault();this.pan(...direction);}
    });
    this.el.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;this.drag={x:e.clientX,y:e.clientY,b:[...this.bounds]};this.el.setPointerCapture(e.pointerId);});
    this.el.addEventListener('pointerup',e=>{
      if(!this.drag)return;const {x,y,b}=this.drag;this.drag=null;
      const dx=(e.clientX-x)/this.el.clientWidth*(b[2]-b[0]),dy=(e.clientY-y)/this.el.clientHeight*(b[3]-b[1]);
      this.bounds=[b[0]-dx,b[1]+dy,b[2]-dx,b[3]+dy];this.clamp();this.draw();
    });
    this.resizeObserver=new ResizeObserver(()=>{if(this.el.clientWidth&&this.el.clientHeight)this.draw();});
    this.resizeObserver.observe(this.el);
  }
  clamp(){
    const b=this.bounds,w=b[2]-b[0],h=b[3]-b[1];
    b[0]=Math.max(-180,Math.min(180-w,b[0]));b[2]=b[0]+w;
    b[1]=Math.max(-90,Math.min(90-h,b[1]));b[3]=b[1]+h;
  }
  pan(dx,dy){const b=this.bounds,w=(b[2]-b[0])*.2,h=(b[3]-b[1])*.2;this.bounds=[b[0]+dx*w,b[1]+dy*h,b[2]+dx*w,b[3]+dy*h];this.clamp();this.draw();}
  zoom(action,center){
    if(action==='home'){this.bounds=[...HOME];this.draw();return;}
    const b=this.bounds,c=center||[(b[0]+b[2])/2,(b[1]+b[3])/2],f=action==='in'?.5:2;
    const w=Math.min(180,Math.max(.00002,(b[2]-b[0])*f)),h=Math.min(90,Math.max(.00002,(b[3]-b[1])*f));
    this.bounds=[c[0]-w/2,c[1]-h/2,c[0]+w/2,c[1]+h/2];this.clamp();this.draw();
  }
  update(records,selected){this.records=records;this.selected=selected;this.draw();}
  select(id){
    this.selected=id;const r=this.records.find(r=>r.id===id);
    if(r && (r.longitude<this.bounds[0]||r.longitude>this.bounds[2]||r.latitude<this.bounds[1]||r.latitude>this.bounds[3]))this.zoom('in',[r.longitude,r.latitude]);
    this.draw();
  }
  draw(){
    const b=this.bounds;
    const width=this.el.clientWidth||600,height=this.el.clientHeight||440;
    // Fit projection to the available viewport without stretching the region.
    const targetRatio=width/height;
    const baseRatio=(b[2]-b[0])*.62/(b[3]-b[1]);
    if(Math.abs(baseRatio-targetRatio)>.01){
      const mid=(b[0]+b[2])/2,span=(b[3]-b[1])*targetRatio/.62;
      b[0]=mid-span/2;b[2]=mid+span/2;
    }
    const points=BORDER.map(([lon,lat])=>`${(lon-b[0])/(b[2]-b[0])*600},${(b[3]-lat)/(b[3]-b[1])*440}`).join(' ');
    const project=(lon,lat)=>[(lon-b[0])/(b[2]-b[0])*600,(b[3]-lat)/(b[3]-b[1])*440];
    let grid='';
    for(let lon=6;lon<=9.5;lon+=.5){const x=project(lon,51)[0];grid+=`<path class="nrw-grid" d="M${x} 0V440"/>`;}
    for(let lat=50.5;lat<=52.5;lat+=.5){const y=project(7,lat)[1];grid+=`<path class="nrw-grid" d="M0 ${y}H600"/>`;}
    const [cx,cy]=project(7.7,51.5);
    const caption=this.records.length?'':`<text class="nrw-map-caption" x="${cx}" y="${cy}" text-anchor="middle">NORDRHEIN<tspan x="${cx}" dy="23">WESTFALEN</tspan></text><text class="nrw-map-subcaption" x="${cx}" y="${cy+47}" text-anchor="middle">NRW</text>`;
    this.el.innerHTML=`<svg viewBox="0 0 600 440" preserveAspectRatio="none" aria-hidden="true">${grid}<polygon points="${points}"/>${caption}</svg>`;
    const symbols={museum:'●',kunstverein:'◆',kunsthalle:'■',off_space:'▲',artist_house:'⌂',private_collection:'◇',sculpture_park:'△',other:'○',unknown:'?'};
    for(const g of clusters(this.records,b,width,height)){
      const button=document.createElement('button');button.className='nrw-pin';button.style.left=`${g.x/width*100}%`;button.style.top=`${g.y/height*100}%`;
      button.textContent=g.records.length>1?String(g.records.length):symbols[g.records[0].facility_type]||'?';
      button.setAttribute('aria-label',g.records.map(r=>r.name).join(', '));
      button.setAttribute('aria-pressed',String(g.records.some(r=>r.id===this.selected)));
      button.addEventListener('click',()=>{
        if(g.records.length>1 && this.bounds[2]-this.bounds[0]>.00003)this.zoom('in',[g.records.reduce((n,r)=>n+r.longitude,0)/g.records.length,g.records.reduce((n,r)=>n+r.latitude,0)/g.records.length]);
        else this.onSelect(g.records[0].id);
      });
      this.el.append(button);
    }
  }
}
