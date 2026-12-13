"""Import the preserved CSV. Existing source rows and IDs must never be reassigned."""
import csv
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ['美術館名','都市','行政管区','種別','主な内容','RuhrKunstMuseen','備考','公式サイト','URL確認','住所','住所確認','Googleマップ','Wikipedia(独語)','Wikipedia確認','今回の確認根拠','今回の確認状況']
KEYS = ['name','city','region','source_type','description_ja','ruhr_member','notes_ja','website_url','website_check','address','address_check','maps_url','wikipedia_url','wikipedia_check','verification_evidence','verification_status']
TYPES = {'美術館':'museum','現代美術館':'museum','大学美術館':'museum','美術協会':'kunstverein','作家館':'artist_house','彫刻公園':'sculpture_park'}
GENRES = {'現代美術館':'contemporary','工芸':'craft_ceramics','宗教美術':'religious','彫刻':'sculpture','彫刻公園':'sculpture','デザイン':'design','古代美術':'ancient','アジア美術':'non_european','民族美術':'non_european'}
TYPE_KEYS = ['museum','kunstverein','kunsthalle','off_space','artist_house','private_collection','sculpture_park','other','unknown']
GENRE_KEYS = ['contemporary','modern','historical','painting','sculpture','photography','media','craft_ceramics','design','religious','non_european','ancient']

def safe_url(value):
    if not value:
        return None
    u = urlsplit(value)
    return value if u.scheme in ('http','https') and u.hostname and not u.username and not u.password else None

def validate(records):
    ids = set()
    for r in records:
        if r['id'] in ids:
            raise ValueError('Duplicate ID: '+r['id'])
        ids.add(r['id'])
        if any(not r.get(k) for k in ['id','name','city','region','source_type','description_ja','verification_status']):
            raise ValueError('Required field missing: '+r['id'])
        if r['facility_type'] not in TYPE_KEYS or any(g not in GENRE_KEYS for g in r['genres']):
            raise ValueError('Invalid classification: '+r['id'])
        if r['region'] not in ['Düsseldorf','Köln','Arnsberg','Münster','Detmold']:
            raise ValueError('Invalid region: '+r['id'])
        lat,lon = r['latitude'],r['longitude']
        if (lat is None) != (lon is None) or (lat is not None and (isinstance(lat,bool) or isinstance(lon,bool) or not -90 <= lat <= 90 or not -180 <= lon <= 180)):
            raise ValueError('Invalid coordinates: '+r['id'])
        if r['coordinate_status'] not in ['unknown','candidate','verified']:
            raise ValueError('Invalid coordinate status')
        if r['coordinate_status']=='verified' and (lat is None or not r['coordinate_source'] or not r['coordinate_checked_at']):
            raise ValueError('Coordinates need evidence: '+r['id'])
        for k in ['website_url','maps_url','wikipedia_url']:
            if r[k] and not safe_url(r[k]):
                raise ValueError('Unsafe URL: '+r['id'])
    return records

def load():
    return validate(json.loads((ROOT/'data/nrw-museums.json').read_text(encoding='utf-8')))

def run():
    source = ROOT/'data/nrw-museums/source.csv'
    target = ROOT/'data/nrw-museums.json'
    previous = json.loads(target.read_text(encoding='utf-8')) if target.exists() else []
    with source.open(encoding='utf-8-sig',newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError('Expected the original 16 CSV columns')
        rows = list(reader)
    if len(rows) != 132:
        raise ValueError('Expected 132 source rows; review count changes explicitly')
    if previous and (len(previous)!=len(rows) or any(p['raw_source']!={k:v or None for k,v in row.items()} for p,row in zip(previous,rows))):
        raise ValueError('Source changed: review stable IDs before importing')
    overrides_path = ROOT/'data/nrw-museums/overrides.json'
    overrides = json.loads(overrides_path.read_text(encoding='utf-8'))
    result=[]
    for n,row in enumerate(rows,1):
        r={k:row[f] or None for f,k in zip(FIELDS,KEYS)}
        r.update(id=f'nrw-{n:04}', raw_source={k:v or None for k,v in row.items()},
                 ruhr_member=True if row['RuhrKunstMuseen']=='○' else None,
                 facility_type=TYPES.get(row['種別'],'unknown'), genres=[GENRES[row['種別']]] if row['種別'] in GENRES else [],
                 latitude=None,longitude=None,coordinate_status='unknown',coordinate_source=None,coordinate_checked_at=None,
                 description_de=None,description_en=None,operating_status='unknown',updated_at=None)
        changes=overrides.get(r['id'],{})
        allowed={'facility_type','genres','latitude','longitude','coordinate_status','coordinate_source','coordinate_checked_at','description_de','description_en','operating_status','updated_at'}
        if set(changes)-allowed:
            raise ValueError('Override attempts to change preserved data')
        r.update(changes)
        result.append(r)
    if set(overrides)-{r['id'] for r in result}:
        raise ValueError('Unknown override ID')
    validate(result)
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    missing={k:sum(not r[k] for r in result) for k in ['address','website_url','wikipedia_url','latitude','description_de']}
    print(json.dumps({'count':len(result),'ruhr_members':sum(r['ruhr_member'] is True for r in result),'missing':missing,'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest()},ensure_ascii=False))

if __name__=='__main__':
    run()
