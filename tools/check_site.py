from html.parser import HTMLParser
from pathlib import Path
import json,subprocess
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1];SITE=ROOT/"site";LANGS=("ru","en","es","zh-CN","pt-BR","de","fr","ja","ko","it")
class Page(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.lang=None
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=="html":self.lang=a.get("lang")
  if tag in ("a","link","script"): 
   key="src" if tag=="script" else "href"
   if a.get(key):self.links.append(a[key])
errors=[];pages=0
root_page=SITE/"index.html"
if not root_page.exists():errors.append("missing language-selecting root index.html")
else:
 raw=root_page.read_text(encoding="utf-8")
 for code in LANGS:
  if f"./{code}/" not in raw:errors.append(f"root language selector misses {code}")
 if "location.replace" not in raw or "meta name=\"description\"" not in raw:errors.append("root language selector or SEO description is missing")
for lang in LANGS:
 for name in ("index.html","history.html","releases.html"):
  f=SITE/lang/name
  if not f.exists():errors.append(f"missing {lang}/{name}");continue
  raw=f.read_text(encoding="utf-8");p=Page();p.feed(raw);pages+=1
  if p.lang!=lang:errors.append(f"{lang}/{name}: html lang mismatch")
  for required in (f"hreflang=\"{lang}\"","hreflang=\"x-default\"","name=\"description\"","rel=\"canonical\""):
   if required not in raw:errors.append(f"{lang}/{name}: missing {required}")
  for url in p.links:
   if url.startswith(("https://","http://","#","mailto:","data:")):continue
   target=(f.parent/url.split("#",1)[0]).resolve()
   if not target.is_relative_to(SITE.resolve()):errors.append(f"{lang}/{name}: path escapes site: {url}");continue
   if target.is_dir():target=target/"index.html"
   if not target.exists():errors.append(f"{lang}/{name}: missing asset {url}")
xml_language_pages=0
for lang in LANGS:
 f=SITE/lang/"help.html"
 if not f.exists():errors.append(f"missing {lang}/help.html");continue
 raw=f.read_text(encoding="utf-8");p=Page();p.feed(raw);xml_language_pages+=1
 if p.lang!=lang:errors.append(f"{lang}/help.html: html lang mismatch")
 for url in p.links:
  if url.startswith(("https://","http://","#","mailto:","data:")):continue
  target=(f.parent/url.split("#",1)[0]).resolve()
  if not target.is_relative_to(SITE.resolve()):errors.append(f"{lang}/help.html: path escapes site: {url}");continue
  if target.is_dir():target=target/"index.html"
  if not target.exists():errors.append(f"{lang}/help.html: missing asset {url}")
xml_license=SITE/"license.html"
if not xml_license.exists():errors.append("missing local license.html")
try:releases=json.loads((SITE/"releases.json").read_text(encoding="utf-8"))
except Exception as exc:errors.append(f"invalid releases JSON: {exc}");releases=[]
seen=set()
for release in releases:
 tag=release.get("tag","");version=release.get("version","")
 if not tag or tag in seen:errors.append(f"release catalogue: missing or duplicate tag {tag!r}")
 seen.add(tag)
 try:
  if tuple(int(part) for part in version.split(".")) >= (8,6,0):errors.append(f"release catalogue includes frozen 8.6+ version {version}")
 except ValueError:errors.append(f"release catalogue: invalid version {version!r}")
 if not release.get("source_url","").startswith("https://codeload.github.com/"):errors.append(f"{tag}: missing direct source archive")
 for asset in release.get("assets",[]):
  if not asset.get("url","").startswith("https://github.com/TPECKA180/living-planet/releases/download/"):errors.append(f"{tag}: binary is not a direct release download")
for lang in LANGS:
 page=SITE/lang/"releases.html"
 if page.exists():
  raw=page.read_text(encoding="utf-8")
  for tag in seen:
   if f'data-search="{tag.lower()} ' not in raw:errors.append(f"{lang}/releases.html: missing release {tag}")
for f in SITE.rglob("*.html"):
 p=Page();p.feed(f.read_text(encoding="utf-8"))
 for url in p.links:
  parsed=urlparse(url)
  if parsed.netloc.lower() in ("github.com","www.github.com") and "/releases/download/" not in parsed.path:
   errors.append(f"{f.relative_to(SITE)}: repository page link would leave the portal: {url}")
xml=(SITE/"sitemap.xml").read_text(encoding="utf-8")
for lang in LANGS:
 for name in ("","history.html","releases.html","help.html"):
  if f"/living-planet/{lang}/{name}" not in xml:errors.append(f"sitemap misses {lang}/{name}")
if r"\\n" in (SITE/"robots.txt").read_text(encoding="utf-8"):errors.append("robots.txt contains literal escapes")
try:history=json.loads((SITE/"history.json").read_text(encoding="utf-8"))
except Exception as exc:errors.append(f"invalid history JSON: {exc}");history=[]
for i,item in enumerate(history):
 if len(item.get("sha",""))!=40:errors.append(f"history record {i}: invalid SHA")
 if not all(item.get(k) for k in ("author","date","subject")):errors.append(f"history record {i}: missing source metadata")
if history:
 count=int(subprocess.check_output(["git","-C",str(ROOT),"rev-list","--count","HEAD"],text=True).strip())
 if len(history)!=count:errors.append(f"history count {len(history)} does not match git {count}")
if errors:raise SystemExit("\n".join(errors))
print(f"Portal check passed: {pages} indexed localized pages plus {xml_language_pages} local help pages, license, language root, metadata, local links/assets, sitemap, and {len(history)} original history records.")
