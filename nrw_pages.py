"""Static, accessible NRW discovery app. No external dependencies."""
import hashlib
import json
from pathlib import Path
from urllib.parse import quote, urlsplit
from html import escape as e
from tools.import_nrw import load, safe_url, TYPE_KEYS, GENRE_KEYS

ROOT=Path(__file__).resolve().parent
STRINGS=json.loads((ROOT/'assets/nrw-museums/strings.json').read_text(encoding='utf-8'))
def _hash(*paths):
    h=hashlib.sha256()
    for path in paths: h.update((ROOT/path).read_bytes())
    return h.hexdigest()[:8]

REGIONS=['Düsseldorf','Köln','Arnsberg','Münster','Detmold']

def shell(lang,depth,title,desc,body,url,alternates,mail):
    root='../'*depth
    site=root+('' if lang=='ja' else lang+'/')
    labels=STRINGS[lang]
    langs=''.join(f'<span lang="{l}" aria-current="page">{l.upper()}</span>' if l==lang else f'<a lang="{l}" hreflang="{l}" href="{root}{e(urlsplit(target).path.lstrip("/"))}">{l.upper()}</a>' for l,target in alternates.items())
    meta=''.join(f'<link rel="alternate" hreflang="{l}" href="{e(target)}">' for l,target in alternates.items())
    version=hashlib.sha256((ROOT/'assets/nrw-museums/map.css').read_bytes()).hexdigest()[:8]
    return f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | NRW Art Map</title><meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#f8f9f6"><link rel="canonical" href="{e(url)}">{meta}
<link rel="icon" href="{root}assets/favicon.png"><link rel="stylesheet" href="{root}assets/nrw-museums/map.css?v={version}">
<script type="importmap">{{"imports":{{"{root}assets/nrw-museums/core.mjs":"{root}assets/nrw-museums/core.mjs?v={_hash('assets/nrw-museums/core.mjs')}"}}}}</script>
<script type="module" src="{root}assets/nrw-museums/app.js?v={_hash('assets/nrw-museums/app.js','assets/nrw-museums/core.mjs','assets/nrw-museums/map.mjs','assets/nrw-museums/strings.json')}"></script></head><body class="nrw-app">
<a class="nrw-skip" href="#main">{e(labels['skip'])}</a>
<header class="nrw-header"><a class="nrw-brand" href="{'../../' if 'data-detail=' in body else './'}"><span class="nrw-brand-mark" aria-hidden="true"><svg viewBox="0 0 20 24"><path d="M4 20V4L16 20V4"/></svg></span><span>NRW <strong>Art Map</strong></span></a>
<nav aria-label="{e(labels['language'])}" class="lang">{langs}</nav><a class="nrw-studio" href="{site}web/">Salon der Glut <span aria-hidden="true">↗</span></a></header>
<main id="main">{body}</main>
<footer class="nrw-footer"><span>NRW Art Map <span class="nrw-muted">by <a class="nrw-muted" href="{site}web/">Salon der Glut</a></span></span><nav aria-label="{e(labels['legal'])}"><a href="mailto:{mail}">{e(labels['contact'])}</a><a href="{root}{'' if lang=='ja' else lang+'/'}privacy/">{e(labels['privacy'])}</a><a href="{root}{'' if lang=='ja' else lang+'/'}impressum/">Impressum</a></nav></footer>
</body></html>'''

def category(r,t):
    typ=t['types'][TYPE_KEYS.index(r['facility_type'])]
    tags=[t['genres'][GENRE_KEYS.index(g)] for g in r['genres']]
    return ' · '.join([typ]+(tags or [t['unknown']]))

def description(r,lang):
    text=r.get('description_'+lang)
    return f'<p>{e(text)}</p>' if text else f'<p class="nrw-muted">{e(STRINGS[lang]["original"])}</p><p lang="ja">{e(r["description_ja"])}</p>'

def links(r,t):
    return ' '.join(f'<a href="{e(safe_url(r[k]),quote=True)}" rel="noreferrer">{e(t[label])} <span class="nrw-muted">({e(t["external"])})</span></a>' for k,label in [('website_url','official'),('maps_url','maps'),('wikipedia_url','wiki')] if safe_url(r[k]))

def card(r,lang):
    t=STRINGS[lang]
    badge='<span class="nrw-member">RuhrKunstMuseen</span>' if r['ruhr_member'] is True else ''
    typ=t['types'][TYPE_KEYS.index(r['facility_type'])]
    tags=''.join(f'<span>{e(t["genres"][GENRE_KEYS.index(g)])}</span>' for g in r['genres'])
    desc=r.get('description_'+lang) or r['description_ja']
    original=f'<span class="nrw-original">{e(t["originalShort"])}</span>' if lang!='ja' and not r.get('description_'+lang) else ''
    return f'''<li class="nrw-card" id="{r['id']}" data-id="{r['id']}"><div class="nrw-card-meta"><span>{e(r['city'])}</span>{badge}</div>
<h2><a class="nrw-detail-link" href="places/{r['id']}/">{e(r['name'])}</a></h2>
<div class="nrw-tags"><span>{e(typ)}</span>{tags}</div><p class="nrw-card-description" lang="{lang if r.get('description_'+lang) else 'ja'}">{e(desc)}</p>{original}
<div class="nrw-card-bottom"><details class="nrw-check"><summary>{e(t['verificationShort'])}</summary><p>{e(t['verification'])}: <span lang="ja">{e(r['verification_status'])}</span></p></details>
<button type="button" class="nrw-select" data-select="{r['id']}" hidden>{e(t['select'])} <span aria-hidden="true">↗</span></button></div></li>'''

def listing(lang,depth,prompt):
    t=STRINGS[lang]
    groups=''
    for key,values,labels in [('type',TYPE_KEYS,t['types']),('genre',GENRE_KEYS+['unknown'],t['genres']+[t['unknown']])]:
        groups+=f'<fieldset><legend>{e(t[key])}</legend>'+''.join(f'<label><input type="checkbox" name="{key}" value="{e(v)}"> {e(label)}</label>' for v,label in zip(values,labels))+'</fieldset>'
    cities=''.join(f'<button type="button" data-city="{e(city)}">{e(city)}</button>' for city in ['Düsseldorf','Köln','Essen','Bonn','Dortmund'])
    return f'''<!-- TODO 本文 --><div class="nrw-heading"><div><h1>{e(t['title'])}</h1><p>{e(t['subtitle'])}</p></div><span class="nrw-area">Nordrhein-Westfalen</span></div>
<section class="nrw" data-nrw data-locale="{lang}" data-source="{'../'*depth}data/nrw-museums.json?v={_hash('data/nrw-museums.json')}">
<noscript><p class="nrw-notice">{e(t['noscript'])}</p></noscript>
<div class="nrw-controls" hidden><div class="nrw-search-row"><label class="nrw-search"><span class="nrw-sr">{e(t['search'])}</span><svg aria-hidden="true" viewBox="0 0 24 24"><circle cx="10" cy="10" r="6.5"/><path d="m15 15 5 5"/></svg><input type="search" id="nrw-search" placeholder="{e(t['search'])}" autocomplete="off"></label>
<button id="nrw-filters"><span aria-hidden="true">☷</span> {e(t['filters'])}<span id="nrw-filter-count" hidden></span></button><button id="nrw-reset">{e(t['reset'])}</button></div>
<div class="nrw-discovery"><div class="nrw-cities" role="group" aria-label="{e(t['cityShortcuts'])}">{cities}</div><div class="nrw-views"><button data-view="list" aria-pressed="true">{e(t['list'])}</button><button data-view="map" aria-pressed="false">{e(t['map'])}</button></div></div>
<div id="nrw-active-filters" role="group" aria-label="{e(t['activeFilters'])}"></div></div>
<div class="nrw-result-bar"><p id="nrw-count" role="status" aria-live="polite">132 {e(t['results'])} · 0 {e(t['mapped'])}</p><span class="nrw-sort">{e(t['sort'])}</span></div>
<dialog id="nrw-dialog" aria-labelledby="nrw-filter-title"><form method="dialog" id="nrw-filter-form"><h2 id="nrw-filter-title">{e(t['filters'])}</h2>{groups}
<label><input type="checkbox" name="ruhr" value="1"> {e(t['ruhr'])}</label><div class="nrw-toolbar"><button value="apply">{e(t['apply'])}</button><button type="button" id="nrw-filter-reset">{e(t['reset'])}</button><button value="cancel">{e(t['cancel'])}</button></div></form></dialog>
<div class="nrw-layout" data-view="list"><div class="nrw-list"><p id="nrw-empty" hidden>{e(t['empty'])}</p><ul id="nrw-results">{''.join(card(r,lang) for r in load())}</ul></div>
<section class="nrw-map" aria-label="{e(t['map'])}" hidden><div class="nrw-map-top"><span>{e(t['mapHeading'])}</span><span class="nrw-map-kind">{e(t['schematic'])}</span></div>
<div class="nrw-map-stage"><div id="nrw-map-canvas" role="group" aria-label="{e(t['mapLabel'])}"></div><div class="nrw-map-zoom"><button data-zoom="in">+ <span class="nrw-sr">{e(t['zoomIn'])}</span></button><button data-zoom="out">− <span class="nrw-sr">{e(t['zoomOut'])}</span></button><button data-zoom="home">{e(t['homeMap'])}</button></div>
<div class="nrw-map-message"><span class="nrw-map-message-icon" aria-hidden="true">i</span><p id="nrw-map-status" role="status">{e(t['noCoordinates'])}</p></div></div>
<div class="nrw-map-bottom"><button id="nrw-extent">{e(t['extent'])}</button><button id="nrw-extent-reset">{e(t['allExtent'])}</button></div><p class="nrw-map-note">{e(t['mapNote'])}</p></section></div>
<section id="nrw-preview" aria-label="{e(t['preview'])}" hidden></section>
<div class="nrw-about"><details><summary>{e(t['about'])}</summary><p>{e(t['intro'])}</p></details><details class="nrw-source"><summary>{e(t['source'])}</summary><p>{e(t['sourceNote'])}</p><p>data/nrw-museums/source.csv</p></details></div></section>'''

def detail(r,lang,depth,prompt,mail):
    t=STRINGS[lang]
    source=''.join(f'<dt lang="ja">{e(k)}</dt><dd lang="ja">{e(str(v)) if v else e(t["unconfirmed"])}</dd>' for k,v in r['raw_source'].items())
    subject=quote('NRW Art Map correction '+r['id'])
    return f'''<!-- TODO 本文 --><article class="nrw nrw-detail" data-detail="{r['id']}">
<p><a class="nrw-back" href="../../">← {e(t['back'])}</a></p><p class="nrw-detail-location">{e(r['city'])} · {e(r['region'])}</p><h1>{e(r['name'])}</h1><p class="nrw-detail-category">{e(category(r,t))}</p>
<div class="nrw-detail-grid"><section class="nrw-detail-main">{description(r,lang)}<h2>{e(t['address'])}</h2><p>{e(r['address'] or t['unconfirmed'])}</p>
<p>{e(t['verification'])}: <span lang="ja">{e(r['verification_status'])}</span></p><p>{e(t['noCoordinates']) if r['coordinate_status']!='verified' else e(r['coordinate_source'])}</p>
<details><summary>{e(t['sourceText'])}</summary><dl>{source}</dl></details></section><aside class="nrw-detail-aside"><h2>{e(t['visit'])}</h2><div class="nrw-links">{links(r,t)}</div><p><a href="mailto:{mail}?subject={subject}">{e(t['correction'])} ({r['id']})</a></p>
<button id="nrw-share" hidden>{e(t['share'])}</button><p id="nrw-share-status" role="status"></p>
<details><summary>{e(t['source'])}</summary><p>{e(t['sourceNote'])}</p></details></aside></div></article>'''
