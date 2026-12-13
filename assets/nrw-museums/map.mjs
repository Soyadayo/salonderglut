// Schematic map of NRW, drawn locally: no tiles, no external requests.
// State border: OpenStreetMap relation 62761, simplified (© OpenStreetMap contributors, ODbL).
const LAT0=51.5,COS=Math.cos(LAT0*Math.PI/180);
const NRW=[5.86,50.32,9.47,52.54];
const BORDER=[[5.866,51.051],[5.878,51.037],[5.879,51.018],[5.906,51.002],[5.904,50.987],[5.893,50.98],[5.897,50.975],[5.955,50.988],[5.968,50.979],[6.027,50.983],[6.015,50.962],[6.005,50.957],[6.017,50.953],[6.018,50.935],[6.051,50.93],[6.054,50.922],[6.094,50.921],[6.081,50.909],[6.075,50.893],[6.088,50.872],[6.074,50.847],[6.057,50.851],[6.055,50.857],[6.019,50.846],[6.016,50.834],[6.025,50.828],[6.025,50.814],[6.004,50.801],[5.985,50.81],[5.975,50.798],[6.028,50.774],[6.018,50.763],[6.028,50.748],[6.04,50.746],[6.033,50.731],[6.039,50.718],[6.044,50.728],[6.073,50.721],[6.115,50.722],[6.166,50.662],[6.188,50.665],[6.192,50.664],[6.195,50.663],[6.197,50.659],[6.196,50.658],[6.184,50.647],[6.187,50.641],[6.197,50.641],[6.199,50.641],[6.202,50.64],[6.204,50.64],[6.222,50.641],[6.226,50.648],[6.228,50.649],[6.23,50.649],[6.234,50.648],[6.246,50.641],[6.262,50.643],[6.264,50.643],[6.266,50.642],[6.274,50.63],[6.269,50.619],[6.248,50.604],[6.25,50.598],[6.236,50.566],[6.234,50.564],[6.228,50.562],[6.227,50.557],[6.225,50.555],[6.21,50.554],[6.208,50.547],[6.198,50.539],[6.197,50.53],[6.199,50.527],[6.203,50.526],[6.207,50.523],[6.227,50.494],[6.27,50.505],[6.297,50.497],[6.309,50.501],[6.335,50.489],[6.351,50.488],[6.337,50.475],[6.344,50.469],[6.34,50.462],[6.372,50.456],[6.377,50.439],[6.367,50.42],[6.366,50.401],[6.343,50.38],[6.361,50.371],[6.368,50.358],[6.399,50.345],[6.408,50.336],[6.406,50.323],[6.426,50.323],[6.424,50.334],[6.415,50.333],[6.407,50.341],[6.397,50.358],[6.406,50.364],[6.395,50.362],[6.397,50.368],[6.389,50.372],[6.392,50.38],[6.385,50.384],[6.413,50.39],[6.422,50.382],[6.415,50.375],[6.421,50.369],[6.43,50.363],[6.435,50.37],[6.447,50.372],[6.45,50.364],[6.46,50.361],[6.452,50.335],[6.465,50.343],[6.485,50.338],[6.504,50.351],[6.507,50.359],[6.517,50.355],[6.515,50.361],[6.529,50.369],[6.558,50.369],[6.603,50.388],[6.604,50.375],[6.627,50.373],[6.624,50.352],[6.637,50.345],[6.65,50.348],[6.658,50.357],[6.656,50.367],[6.668,50.372],[6.687,50.359],[6.699,50.336],[6.732,50.353],[6.777,50.358],[6.777,50.364],[6.797,50.36],[6.802,50.367],[6.784,50.374],[6.769,50.393],[6.785,50.421],[6.77,50.425],[6.771,50.436],[6.761,50.431],[6.746,50.436],[6.744,50.441],[6.765,50.451],[6.767,50.458],[6.757,50.463],[6.758,50.471],[6.746,50.466],[6.745,50.473],[6.801,50.491],[6.812,50.472],[6.856,50.453],[6.868,50.456],[6.881,50.466],[6.902,50.469],[6.9,50.478],[6.906,50.485],[6.898,50.492],[6.906,50.502],[6.888,50.508],[6.898,50.518],[6.884,50.52],[6.882,50.527],[6.902,50.531],[6.9,50.527],[6.909,50.526],[6.93,50.533],[6.922,50.554],[6.931,50.56],[6.951,50.563],[6.957,50.557],[6.972,50.556],[6.983,50.566],[6.998,50.565],[7.056,50.606],[7.068,50.594],[7.09,50.586],[7.104,50.591],[7.115,50.612],[7.148,50.6],[7.155,50.615],[7.173,50.612],[7.174,50.619],[7.189,50.624],[7.191,50.636],[7.203,50.65],[7.211,50.648],[7.213,50.623],[7.282,50.628],[7.322,50.642],[7.334,50.638],[7.359,50.651],[7.356,50.665],[7.369,50.671],[7.372,50.682],[7.365,50.687],[7.368,50.698],[7.357,50.698],[7.374,50.718],[7.437,50.71],[7.449,50.718],[7.479,50.718],[7.501,50.73],[7.52,50.729],[7.519,50.737],[7.521,50.734],[7.551,50.747],[7.584,50.739],[7.594,50.744],[7.589,50.757],[7.601,50.768],[7.656,50.768],[7.663,50.773],[7.659,50.785],[7.677,50.781],[7.683,50.794],[7.675,50.802],[7.679,50.81],[7.659,50.82],[7.7,50.826],[7.73,50.851],[7.763,50.845],[7.752,50.85],[7.766,50.857],[7.748,50.867],[7.759,50.879],[7.753,50.888],[7.76,50.9],[7.745,50.905],[7.747,50.912],[7.735,50.918],[7.776,50.93],[7.793,50.942],[7.813,50.94],[7.828,50.929],[7.849,50.928],[7.833,50.907],[7.829,50.882],[7.882,50.874],[7.906,50.848],[7.958,50.849],[7.967,50.844],[7.968,50.836],[7.978,50.834],[7.974,50.804],[7.964,50.783],[7.984,50.761],[8.04,50.727],[8.039,50.697],[8.06,50.695],[8.079,50.707],[8.1,50.703],[8.126,50.686],[8.131,50.697],[8.143,50.696],[8.167,50.736],[8.159,50.743],[8.164,50.745],[8.147,50.755],[8.153,50.761],[8.136,50.767],[8.142,50.771],[8.13,50.779],[8.128,50.786],[8.134,50.787],[8.126,50.788],[8.165,50.803],[8.184,50.826],[8.227,50.848],[8.27,50.883],[8.292,50.882],[8.305,50.861],[8.339,50.866],[8.358,50.861],[8.369,50.865],[8.372,50.874],[8.385,50.876],[8.387,50.892],[8.434,50.918],[8.46,50.92],[8.449,50.94],[8.462,50.95],[8.458,50.966],[8.478,50.969],[8.474,50.976],[8.496,50.988],[8.513,51.009],[8.538,51.02],[8.521,51.043],[8.508,51.037],[8.504,51.041],[8.514,51.051],[8.521,51.05],[8.527,51.063],[8.503,51.075],[8.508,51.085],[8.551,51.104],[8.656,51.095],[8.69,51.109],[8.72,51.11],[8.719,51.116],[8.701,51.117],[8.692,51.132],[8.713,51.152],[8.758,51.177],[8.75,51.181],[8.75,51.198],[8.768,51.209],[8.741,51.219],[8.727,51.25],[8.737,51.261],[8.721,51.268],[8.721,51.275],[8.692,51.277],[8.68,51.268],[8.628,51.261],[8.626,51.254],[8.611,51.247],[8.59,51.25],[8.578,51.267],[8.556,51.277],[8.592,51.303],[8.605,51.324],[8.638,51.344],[8.654,51.34],[8.66,51.354],[8.683,51.363],[8.676,51.371],[8.69,51.376],[8.733,51.372],[8.804,51.391],[8.837,51.388],[8.854,51.377],[8.89,51.392],[8.939,51.389],[8.941,51.41],[8.952,51.413],[8.949,51.425],[8.919,51.43],[8.922,51.446],[8.891,51.478],[8.905,51.49],[9.02,51.519],[9.039,51.502],[9.061,51.499],[9.077,51.503],[9.092,51.494],[9.077,51.465],[9.087,51.461],[9.089,51.447],[9.103,51.443],[9.136,51.45],[9.146,51.442],[9.162,51.445],[9.174,51.463],[9.185,51.467],[9.216,51.46],[9.216,51.481],[9.225,51.49],[9.239,51.491],[9.24,51.497],[9.264,51.498],[9.27,51.507],[9.287,51.515],[9.309,51.512],[9.316,51.523],[9.31,51.531],[9.32,51.547],[9.316,51.553],[9.33,51.556],[9.348,51.577],[9.374,51.591],[9.337,51.615],[9.371,51.619],[9.375,51.626],[9.399,51.624],[9.427,51.631],[9.445,51.644],[9.438,51.652],[9.415,51.646],[9.375,51.65],[9.38,51.667],[9.397,51.673],[9.386,51.69],[9.402,51.704],[9.387,51.719],[9.394,51.732],[9.375,51.744],[9.385,51.751],[9.384,51.758],[9.403,51.76],[9.415,51.775],[9.449,51.795],[9.436,51.797],[9.44,51.804],[9.427,51.811],[9.441,51.825],[9.439,51.83],[9.443,51.828],[9.433,51.841],[9.462,51.859],[9.458,51.863],[9.405,51.856],[9.365,51.865],[9.335,51.854],[9.323,51.855],[9.335,51.856],[9.344,51.88],[9.341,51.908],[9.315,51.923],[9.287,51.921],[9.274,51.93],[9.277,51.944],[9.263,51.947],[9.272,51.95],[9.271,51.955],[9.286,51.957],[9.274,51.974],[9.267,51.97],[9.268,51.975],[9.259,51.978],[9.217,51.974],[9.209,51.96],[9.187,51.965],[9.188,51.973],[9.176,51.981],[9.197,51.997],[9.179,52.003],[9.197,52.013],[9.177,52.034],[9.174,52.059],[9.181,52.068],[9.194,52.07],[9.176,52.086],[9.154,52.092],[9.155,52.098],[9.134,52.094],[9.136,52.106],[9.159,52.119],[9.154,52.129],[9.129,52.135],[9.13,52.14],[9.107,52.132],[9.088,52.135],[9.081,52.141],[9.068,52.14],[9.072,52.145],[9.067,52.15],[9.018,52.132],[9.011,52.136],[9.017,52.148],[9.012,52.161],[9.022,52.172],[9.011,52.173],[9.001,52.188],[8.986,52.195],[9.007,52.19],[9.014,52.195],[9.022,52.183],[9.046,52.183],[9.046,52.21],[9.037,52.224],[9.053,52.221],[9.077,52.234],[9.035,52.25],[8.975,52.263],[8.979,52.275],[8.963,52.279],[8.988,52.287],[8.988,52.312],[8.998,52.318],[8.998,52.326],[9.019,52.331],[9.028,52.346],[9.06,52.339],[9.059,52.347],[9.084,52.355],[9.098,52.371],[9.101,52.38],[9.095,52.386],[9.123,52.403],[9.124,52.423],[9.11,52.422],[9.105,52.427],[9.113,52.427],[9.11,52.435],[9.095,52.443],[9.103,52.457],[9.126,52.468],[9.124,52.475],[9.138,52.475],[9.134,52.484],[9.113,52.486],[9.099,52.497],[9.053,52.5],[9.044,52.483],[9.023,52.477],[9.017,52.46],[8.978,52.451],[8.988,52.445],[8.979,52.436],[8.987,52.432],[8.962,52.425],[8.958,52.417],[8.94,52.415],[8.948,52.414],[8.937,52.402],[8.893,52.406],[8.889,52.396],[8.867,52.396],[8.853,52.389],[8.788,52.399],[8.747,52.388],[8.725,52.401],[8.715,52.392],[8.706,52.395],[8.711,52.408],[8.705,52.419],[8.718,52.429],[8.703,52.444],[8.711,52.465],[8.709,52.477],[8.697,52.487],[8.702,52.503],[8.686,52.512],[8.69,52.519],[8.671,52.517],[8.652,52.531],[8.557,52.499],[8.509,52.515],[8.482,52.497],[8.459,52.492],[8.454,52.461],[8.43,52.448],[8.418,52.449],[8.418,52.445],[8.4,52.451],[8.363,52.443],[8.348,52.452],[8.297,52.456],[8.308,52.444],[8.304,52.434],[8.31,52.438],[8.322,52.426],[8.316,52.413],[8.323,52.409],[8.312,52.407],[8.394,52.384],[8.442,52.361],[8.461,52.317],[8.471,52.316],[8.458,52.303],[8.466,52.268],[8.459,52.258],[8.469,52.248],[8.46,52.243],[8.461,52.229],[8.442,52.214],[8.455,52.199],[8.517,52.185],[8.481,52.16],[8.453,52.155],[8.411,52.137],[8.404,52.124],[8.411,52.115],[8.405,52.111],[8.373,52.11],[8.364,52.118],[8.324,52.126],[8.31,52.118],[8.285,52.126],[8.287,52.135],[8.268,52.132],[8.263,52.12],[8.247,52.122],[8.22,52.106],[8.193,52.072],[8.152,52.076],[8.096,52.057],[8.093,52.063],[8.067,52.068],[8.048,52.063],[8.033,52.068],[7.994,52.05],[7.981,52.036],[7.917,52.052],[7.921,52.058],[7.885,52.083],[7.958,52.105],[7.972,52.116],[8.008,52.115],[8.003,52.149],[7.997,52.154],[8.002,52.16],[8.023,52.16],[8.017,52.172],[7.934,52.177],[7.913,52.185],[7.9,52.207],[7.907,52.208],[7.915,52.223],[7.926,52.225],[7.924,52.262],[7.957,52.273],[7.931,52.286],[7.932,52.302],[7.989,52.303],[7.991,52.309],[7.978,52.312],[7.949,52.335],[7.953,52.347],[7.942,52.348],[7.944,52.355],[7.937,52.365],[7.922,52.366],[7.892,52.381],[7.843,52.369],[7.807,52.372],[7.714,52.401],[7.703,52.433],[7.683,52.458],[7.658,52.459],[7.604,52.475],[7.583,52.455],[7.571,52.432],[7.564,52.432],[7.604,52.421],[7.583,52.404],[7.572,52.38],[7.582,52.377],[7.572,52.379],[7.56,52.372],[7.564,52.371],[7.531,52.37],[7.505,52.361],[7.438,52.333],[7.426,52.314],[7.403,52.313],[7.397,52.306],[7.386,52.309],[7.362,52.288],[7.317,52.28],[7.298,52.264],[7.156,52.266],[7.121,52.261],[7.105,52.245],[7.066,52.241],[7.039,52.228],[6.989,52.227],[6.951,52.181],[6.908,52.176],[6.88,52.156],[6.873,52.13],[6.855,52.12],[6.761,52.119],[6.755,52.095],[6.745,52.093],[6.751,52.085],[6.735,52.075],[6.695,52.07],[6.687,52.056],[6.688,52.04],[6.714,52.04],[6.753,52.028],[6.811,51.998],[6.808,51.995],[6.827,51.994],[6.833,51.972],[6.829,51.964],[6.799,51.959],[6.789,51.93],[6.732,51.899],[6.722,51.896],[6.695,51.916],[6.684,51.918],[6.634,51.901],[6.586,51.894],[6.561,51.882],[6.544,51.885],[6.473,51.854],[6.451,51.865],[6.432,51.859],[6.427,51.866],[6.391,51.874],[6.388,51.862],[6.409,51.853],[6.402,51.845],[6.407,51.828],[6.402,51.827],[6.363,51.835],[6.36,51.846],[6.347,51.851],[6.306,51.849],[6.299,51.868],[6.28,51.874],[6.262,51.868],[6.21,51.869],[6.184,51.883],[6.191,51.892],[6.154,51.905],[6.126,51.898],[6.118,51.902],[6.103,51.892],[6.137,51.886],[6.145,51.87],[6.167,51.862],[6.167,51.841],[6.101,51.849],[6.063,51.865],[6.06,51.858],[6.051,51.857],[6.055,51.852],[6.036,51.843],[6.029,51.845],[5.994,51.831],[5.963,51.837],[5.945,51.824],[5.958,51.817],[5.948,51.816],[5.948,51.811],[5.979,51.798],[5.975,51.785],[5.99,51.783],[5.982,51.774],[5.992,51.77],[5.952,51.749],[5.955,51.738],[5.994,51.738],[6.045,51.717],[6.026,51.709],[6.032,51.674],[6.118,51.656],[6.094,51.622],[6.091,51.606],[6.121,51.593],[6.131,51.581],[6.157,51.567],[6.177,51.539],[6.2,51.527],[6.212,51.513],[6.213,51.491],[6.224,51.469],[6.205,51.4],[6.227,51.4],[6.214,51.39],[6.226,51.36],[6.19,51.339],[6.194,51.335],[6.169,51.333],[6.124,51.275],[6.073,51.243],[6.086,51.223],[6.068,51.221],[6.073,51.183],[6.082,51.172],[6.1,51.17],[6.165,51.194],[6.181,51.186],[6.139,51.173],[6.175,51.158],[6.163,51.149],[6.092,51.135],[6.087,51.125],[6.06,51.116],[6.037,51.097],[5.998,51.084],[5.97,51.061],[5.969,51.047],[5.958,51.041],[5.958,51.035],[5.938,51.035],[5.913,51.067],[5.892,51.053],[5.866,51.051]];
// [name, lon, lat, rank]: rank 1 always shown, 2 and 3 appear as you zoom in.
const CITIES=[['Köln',6.958,50.938,1],['Düsseldorf',6.776,51.227,1],['Dortmund',7.466,51.514,1],['Essen',7.012,51.456,1],['Münster',7.626,51.961,1],['Bielefeld',8.533,52.021,1],['Bonn',7.098,50.737,1],['Aachen',6.084,50.775,1],['Paderborn',8.757,51.719,1],['Siegen',8.024,50.875,1],
['Duisburg',6.762,51.434,2],['Bochum',7.216,51.482,2],['Wuppertal',7.151,51.256,2],['Mönchengladbach',6.443,51.181,2],['Krefeld',6.585,51.339,2],['Hagen',7.463,51.367,2],['Gelsenkirchen',7.086,51.518,2],['Kleve',6.139,51.789,2],['Neuss',6.692,51.198,2],['Herford',8.674,52.114,2],['Soest',8.106,51.571,2],['Recklinghausen',7.197,51.614,2],
['Oberhausen',6.851,51.47,3],['Mülheim',6.883,51.427,3],['Solingen',7.084,51.171,3],['Leverkusen',6.984,51.046,3],['Hamm',7.815,51.681,3],['Herne',7.219,51.538,3],['Bottrop',6.929,51.524,3],['Marl',7.09,51.657,3],['Lemgo',8.9,52.028,3],['Unna',7.689,51.535,3],['Witten',7.335,51.443,3],['Düren',6.483,50.804,3],['Brühl',6.905,50.829,3],['Ahlen',7.891,51.763,3],['Troisdorf',7.155,50.816,3],['Monschau',6.243,50.555,3]];
const SYMBOLS={museum:'●',kunstverein:'◆',kunsthalle:'■',off_space:'▲',artist_house:'⌂',private_collection:'◇',sculpture_park:'△',other:'○',unknown:'●'};
const MAX_K=40000,CLUSTER_PX=34,DRAG_PX=5;
const svgNS='http://www.w3.org/2000/svg';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

export class LocalMap {
  constructor(container,onSelect,strings) {
    this.el=container;this.onSelect=onSelect;this.t=strings;this.records=[];this.selected=null;
    this.cx=(NRW[0]+NRW[2])/2;this.cy=(NRW[1]+NRW[3])/2;this.k=0;this.pointers=new Map();this.gesture=null;this.moved=false;
    this.el.tabIndex=0;this.el.setAttribute('role','group');this.el.classList.add('nrw-map-live');
    this.svg=document.createElementNS(svgNS,'svg');this.svg.setAttribute('aria-hidden','true');
    this.layer=document.createElement('div');this.layer.className='nrw-pins';
    this.popup=document.createElement('div');this.popup.className='nrw-map-popup';this.popup.hidden=true;
    this.el.replaceChildren(this.svg,this.layer,this.popup);
    this.el.addEventListener('keydown',e=>{
      const d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,1],ArrowDown:[0,-1]}[e.key];
      if(e.target!==this.el)return;
      if(d){e.preventDefault();this.pan(...d);}
      else if(e.key==='+'||e.key==='='){e.preventDefault();this.zoom('in');}
      else if(e.key==='-'){e.preventDefault();this.zoom('out');}
    });
    this.el.addEventListener('keydown',e=>{if(e.key==='Escape'&&!this.popup.hidden){this.closePopup();this.el.focus();}});
    this.el.addEventListener('wheel',e=>{
      e.preventDefault();const r=this.el.getBoundingClientRect();
      this.zoomAt(Math.exp(-e.deltaY*(e.deltaMode?0.05:0.0022)),e.clientX-r.left,e.clientY-r.top);
    },{passive:false});
    this.el.addEventListener('dblclick',e=>{
      if(e.target.closest('button,.nrw-map-popup'))return;
      const r=this.el.getBoundingClientRect();this.zoomAt(2,e.clientX-r.left,e.clientY-r.top);
    });
    this.el.addEventListener('pointerdown',e=>this.down(e));
    this.el.addEventListener('pointermove',e=>this.move(e));
    for(const type of ['pointerup','pointercancel','lostpointercapture'])this.el.addEventListener(type,e=>this.up(e));
    // A drag that starts on a pin must not also count as a click on it.
    this.el.addEventListener('click',e=>{if(this.moved){e.stopPropagation();e.preventDefault();this.moved=false;}},true);
    this.el.addEventListener('click',e=>{if(!this.popup.hidden&&!e.target.closest('.nrw-map-popup,.nrw-pin'))this.closePopup();});
    this.resizeObserver=new ResizeObserver(()=>{if(this.w&&this.h){if(!this.k)this.fit(NRW,16);this.draw();}});
    this.resizeObserver.observe(this.el);
  }
  get w(){return this.el.clientWidth;}
  get h(){return this.el.clientHeight;}
  get homeK(){const w=Math.max(this.w-32,100),h=Math.max(this.h-32,100);return Math.min(w/((NRW[2]-NRW[0])*COS),h/(NRW[3]-NRW[1]));}
  clampK(k){return Math.min(MAX_K,Math.max(this.homeK*.6,k));}
  project(lon,lat){return [(lon-this.cx)*this.k*COS+this.w/2,(this.cy-lat)*this.k+this.h/2];}
  unproject(x,y){return [this.cx+(x-this.w/2)/(this.k*COS),this.cy-(y-this.h/2)/this.k];}
  get bounds(){const [a,b]=this.unproject(0,this.h),[c,d]=this.unproject(this.w,0);return [a,b,c,d];}
  set bounds(b){this.fit(b,0);}
  fit(b,pad=24){
    const w=Math.max(this.w-2*pad,40),h=Math.max(this.h-2*pad,40);
    const kx=b[2]>b[0]?w/((b[2]-b[0])*COS):Infinity,ky=b[3]>b[1]?h/(b[3]-b[1]):Infinity;
    this.k=this.clampK(Math.min(kx,ky));this.cx=(b[0]+b[2])/2;this.cy=(b[1]+b[3])/2;
  }
  zoomAt(f,x,y){
    const [lon,lat]=this.unproject(x,y);this.k=this.clampK(this.k*f);
    this.cx=lon-(x-this.w/2)/(this.k*COS);this.cy=lat+(y-this.h/2)/this.k;this.closePopup();this.schedule();
  }
  zoom(action,center){
    if(action==='home'){this.fit(NRW,16);this.closePopup();this.draw();return;}
    if(center){this.cx=center[0];this.cy=center[1];}
    this.zoomAt(action==='in'?2:.5,this.w/2,this.h/2);
  }
  pan(dx,dy){this.cx+=dx*.2*this.w/(this.k*COS);this.cy+=dy*.2*this.h/this.k;this.closePopup();this.schedule();}
  update(records,selected,{fit=false}={}){
    const key=records.map(r=>r.id).join();
    if(fit&&key!==this.key&&records.length&&this.w)this.fitRecords(records);
    this.key=key;this.records=records;this.selected=selected;this.draw();
  }
  fitRecords(records){
    const lons=records.map(r=>r.longitude),lats=records.map(r=>r.latitude);
    this.fit([Math.min(...lons),Math.min(...lats),Math.max(...lons),Math.max(...lats)],50);
    this.k=Math.min(this.k,this.clampK(this.homeK*25));this.closePopup();
  }
  select(id){
    this.selected=id;const r=this.records.find(r=>r.id===id);
    if(r){
      const cityK=this.homeK*8;
      const [x,y]=this.project(r.longitude,r.latitude);
      if(this.k<cityK){this.k=this.clampK(cityK);this.cx=r.longitude;this.cy=r.latitude;}
      else if(x<40||y<40||x>this.w-40||y>this.h-40){this.cx=r.longitude;this.cy=r.latitude;}
    }
    this.closePopup();this.draw();
  }
  schedule(){if(!this.raf)this.raf=requestAnimationFrame(()=>{this.raf=0;this.draw();});}
  down(e){
    if(e.button>0||e.target.closest('.nrw-map-popup'))return;
    this.pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
    this.startGesture();if(this.pointers.size===1)this.moved=false;
  }
  startGesture(){
    const p=[...this.pointers.values()];
    if(p.length===1)this.gesture={type:'drag',x:p[0].x,y:p[0].y,cx:this.cx,cy:this.cy};
    else if(p.length===2){
      const r=this.el.getBoundingClientRect(),mx=(p[0].x+p[1].x)/2-r.left,my=(p[0].y+p[1].y)/2-r.top;
      this.gesture={type:'pinch',d:Math.hypot(p[0].x-p[1].x,p[0].y-p[1].y)||1,k:this.k,anchor:this.unproject(mx,my)};
    }
  }
  move(e){
    if(!this.pointers.has(e.pointerId)||!this.gesture)return;
    this.pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
    const g=this.gesture,p=[...this.pointers.values()];
    if(g.type==='drag'&&p.length===1){
      const dx=p[0].x-g.x,dy=p[0].y-g.y;
      if(!this.moved&&Math.hypot(dx,dy)<DRAG_PX)return;
      if(!this.moved){this.moved=true;this.el.setPointerCapture(e.pointerId);this.el.classList.add('is-dragging');this.closePopup();}
      this.cx=g.cx-dx/(this.k*COS);this.cy=g.cy+dy/this.k;this.schedule();
    } else if(g.type==='pinch'&&p.length===2){
      this.moved=true;
      const r=this.el.getBoundingClientRect(),mx=(p[0].x+p[1].x)/2-r.left,my=(p[0].y+p[1].y)/2-r.top;
      this.k=this.clampK(g.k*Math.hypot(p[0].x-p[1].x,p[0].y-p[1].y)/g.d);
      this.cx=g.anchor[0]-(mx-this.w/2)/(this.k*COS);this.cy=g.anchor[1]+(my-this.h/2)/this.k;this.schedule();
    }
  }
  up(e){
    if(!this.pointers.delete(e.pointerId))return;
    this.el.classList.remove('is-dragging');
    if(this.pointers.size)this.startGesture();else this.gesture=null;
  }
  closePopup(){if(!this.popup.hidden){this.popup.hidden=true;this.popup.replaceChildren();}}
  openPopup(group,x,y){
    this.popup.replaceChildren();
    const list=document.createElement('ul');
    for(const r of group.records){
      const li=document.createElement('li'),b=document.createElement('button');
      b.type='button';b.innerHTML=`<span>${esc(r.name)}</span><small>${esc(r.city)}</small>`;
      b.addEventListener('click',()=>{this.closePopup();this.onSelect(r.id);});li.append(b);list.append(li);
    }
    this.popup.append(list);this.popup.hidden=false;
    const pw=Math.min(280,this.w-24);this.popup.style.width=pw+'px';
    this.popup.style.left=Math.max(12,Math.min(this.w-pw-12,x-pw/2))+'px';
    const below=y<this.h/2;this.popup.style.top=below?(y+26)+'px':'';this.popup.style.bottom=below?'':(this.h-y+26)+'px';
    this.popup.querySelector('button').focus({preventScroll:true});
  }
  clusters(){
    const groups=[],pad=30;
    for(const r of this.records){
      const [x,y]=this.project(r.longitude,r.latitude);
      if(x<-pad||y<-pad||x>this.w+pad||y>this.h+pad)continue;
      const g=groups.find(g=>Math.abs(g.x-x)<CLUSTER_PX&&Math.abs(g.y-y)<CLUSTER_PX);
      if(g){g.records.push(r);g.sx+=x;g.sy+=y;g.x=g.sx/g.records.length;g.y=g.sy/g.records.length;}
      else groups.push({records:[r],x,y,sx:x,sy:y});
    }
    return groups;
  }
  draw(){
    if(!this.w||!this.h)return;
    if(!this.k)this.fit(NRW,16);
    const w=this.w,h=this.h,zoom=this.k/this.homeK;
    const d='M'+BORDER.map(([lon,lat])=>this.project(lon,lat).map(v=>v.toFixed(1)).join(' ')).join('L')+'Z';
    let cities='';
    for(const [name,lon,lat,rank] of CITIES){
      if(rank===2&&zoom<1.8||rank===3&&zoom<3.5)continue;
      const [x,y]=this.project(lon,lat);if(x<-60||y<-20||x>w+60||y>h+20)continue;
      cities+=`<g class="nrw-city nrw-city-${rank}"><circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="2.2"/><text x="${(x+5).toFixed(1)}" y="${(y-5).toFixed(1)}">${esc(name)}</text></g>`;
    }
    const [cx,cy]=this.project(7.7,51.5);
    const caption=this.records.length?'':`<text class="nrw-map-caption" x="${cx}" y="${cy}" text-anchor="middle">NORDRHEIN<tspan x="${cx}" dy="23">WESTFALEN</tspan></text>`;
    this.svg.setAttribute('viewBox',`0 0 ${w} ${h}`);
    this.svg.innerHTML=`<path class="nrw-land" d="${d}"/>${caption}${cities}<text class="nrw-attribution" x="${w-8}" y="${h-8}" text-anchor="end">Grenze © OpenStreetMap</text>`;
    const showNames=zoom>=6;
    const fragment=document.createDocumentFragment();
    for(const g of this.clusters()){
      const one=g.records.length===1,r=g.records[0],chosen=g.records.some(r=>r.id===this.selected);
      const b=document.createElement('button');b.type='button';
      b.className='nrw-pin '+(one?'nrw-pin--one':'nrw-pin--group');
      b.style.left=g.x+'px';b.style.top=g.y+'px';
      b.setAttribute('aria-pressed',String(chosen));
      if(one){
        b.innerHTML=`<span aria-hidden="true">${SYMBOLS[r.facility_type]||'●'}</span><span class="nrw-pin-label${showNames||chosen?' is-shown':''}">${esc(r.name)}</span>`;
        b.setAttribute('aria-label',`${r.name}, ${r.city}`);
        b.addEventListener('click',()=>this.onSelect(r.id));
      } else {
        b.textContent=String(g.records.length);
        b.setAttribute('aria-label',g.records.map(r=>r.name).join(', '));
        b.addEventListener('click',e=>{
          e.stopPropagation();
          const lons=g.records.map(r=>r.longitude),lats=g.records.map(r=>r.latitude);
          const box=[Math.min(...lons),Math.min(...lats),Math.max(...lons),Math.max(...lats)];
          const spread=Math.max((box[2]-box[0])*COS,box[3]-box[1]);
          if(spread<.002||this.k>=MAX_K*.5)this.openPopup(g,g.x,g.y);
          else{this.fit(box,70);this.closePopup();this.draw();}
        });
      }
      if(chosen)b.classList.add('is-selected');
      fragment.append(b);
    }
    this.layer.replaceChildren(fragment);
  }
}
