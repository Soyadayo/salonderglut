import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {normalize,readState,writeState,searchRecords,verified,clusters,safeURL} from '../assets/nrw-museums/core.mjs';
const records=JSON.parse(readFileSync(new URL('../data/nrw-museums.json',import.meta.url)));
const empty=()=>readState('',records.map(r=>r.id));
test('all real records preserved, coordinates not invented',()=>{
 assert.equal(records.length,132);assert.equal(new Set(records.map(r=>r.id)).size,132);
 assert.equal(records.filter(verified).length,0);assert.equal(searchRecords(records,empty()).length,132);
 assert.equal(records.filter(r=>r.ruhr_member===true).length,22);
 assert.equal(records[0].id,'nrw-0001');assert.equal(records[1].id,'nrw-0002');
});
test('German normalization, AND terms, case, zero results',()=>{
 assert.equal(normalize('DÜSSELDORF Straße'),normalize('Duesseldorf Strasse'));
 assert.deepEqual(searchRecords(records,{...empty(),q:'DÜSSELDORF'}),searchRecords(records,{...empty(),q:'Duesseldorf'}));
 const results=searchRecords(records,{...empty(),q:'K20 Duesseldorf'});assert.equal(results.length,1);
 assert.equal(searchRecords(records,{...empty(),q:'no-such-facility-abcdefgh'}).length,0);
});
test('OR within and AND across groups; unknown and Ruhr',()=>{
 const s={...empty(),type:['museum','kunstverein'],region:['Düsseldorf'],ruhr:true};
 assert.deepEqual(searchRecords(records,s).map(r=>r.id),records.filter(r=>['museum','kunstverein'].includes(r.facility_type)&&r.region==='Düsseldorf'&&r.ruhr_member===true).sort((a,b)=>a.name.localeCompare(b.name,'de')||a.id.localeCompare(b.id)).map(r=>r.id));
 assert.equal(searchRecords(records,{...empty(),genre:['unknown']}).length,records.filter(r=>!r.genres.length).length);
 assert.equal(searchRecords(records,{...empty(),ruhr:true}).length,22);
});
test('URL roundtrip, invalid values and bounds',()=>{
 const s={...empty(),q:'K20 & art',type:['museum'],view:'map',selected:records[0].id,bbox:[6,50,8,52]};
 assert.deepEqual(readState(writeState(s),records.map(r=>r.id)),s);
 const invalid=readState('?region=bogus&type=bogus&genre=bogus&selected=bad&bbox=0,,1,2',[]);
 assert.deepEqual(invalid.type,[]);assert.equal(invalid.bbox,null);assert.equal(invalid.selected,null);
 assert.equal(searchRecords(records,{...empty(),bbox:[6,50,8,52]}).length,0);
});
test('safe links reject executable and credential URLs',()=>{
 for(const value of ['javascript:alert(1)','data:text/html,test','ftp://example.com','https://user:pass@example.com',null])assert.equal(safeURL(value),null);
 assert.equal(safeURL('https://example.com'),'https://example.com/');
});
test('isolated verified fixtures cluster; candidate and incomplete evidence excluded',()=>{
 const base={...records[0],latitude:51,longitude:7,coordinate_status:'verified',coordinate_source:'TEST ONLY',coordinate_checked_at:'2026-12-13'};
 const fixtures=[base,{...base,id:'TEST-2',name:'TEST 2',longitude:7.001}];
 assert.equal(clusters(fixtures,[5,50,10,53]).length,1);
 assert.equal(clusters(fixtures,[5,50,10,53])[0].records.length,2);
 assert.equal(verified({...base,coordinate_source:null}),false);
 assert.equal(verified({...base,coordinate_status:'candidate'}),false);
});
