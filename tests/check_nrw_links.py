"""Check local href/src links in generated pages without requesting third parties."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote

ROOT=Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        self.links += [v for k,v in attrs if k in ['href','src'] and v]

def run():
    errors=[];count=0
    for file in ROOT.rglob('*.html'):
        if any(part.startswith('.') for part in file.relative_to(ROOT).parts):continue
        parser=Links();parser.feed(file.read_text(encoding='utf-8'))
        for value in parser.links:
            u=urlsplit(value)
            if u.scheme or u.netloc or not u.path:continue
            target=(ROOT/u.path.lstrip('/')) if u.path.startswith('/') else file.parent/u.path
            target=Path(unquote(str(target))).resolve()
            if target.is_dir():target=target/'index.html'
            count+=1
            if not target.is_file():errors.append((str(file.relative_to(ROOT)),value))
    if errors:raise AssertionError(errors)
    print(f'Local links passed: {count} href/src targets')

if __name__=='__main__':run()
