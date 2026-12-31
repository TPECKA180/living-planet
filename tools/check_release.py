"""The publication allowlist deliberately has no knowledge of local save paths."""
from pathlib import Path
import ast,hashlib,json,re,sys
ROOT=Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:sys.path.insert(0,str(ROOT))
ROOT_FILES={'AGENTS.md','main.py','README.md','CHANGELOG.md','RELEASE_NOTES.md','SETUPGAME.exe','CONTRIBUTING.md','requirements.txt','config.example.json','install.bat','run.bat','.gitignore','.gitattributes'}
FOLDERS={'planet','tests','docs','tools','.github','setup','models','localization','site'}
FORBIDDEN={'__pycache__','.git','.venv','saves','data','logs','work','backups','states'}

def public_files(root=ROOT):
    files=[]
    for path in sorted(root.rglob('*')):
        if not path.is_file():continue
        rel=path.relative_to(root)
        if any(p in FORBIDDEN for p in rel.parts):continue
        if len(rel.parts)==1 and rel.name not in ROOT_FILES:continue
        if len(rel.parts)>1 and rel.parts[0] not in FOLDERS:continue
        if path.suffix not in ('.py','.md','.html','.png','.ico','.otf','.exe','.json','.txt','.yml','.yaml','.bat','.iss','.css','.js','.xml','') and path.name not in ('.gitignore','.gitattributes'):continue
        if path.name=='config.json' or path.suffix in ('.jsonl','.sqlite3','.db','.log','.pyc'):continue
        files.append(path)
    return files

def check(root=ROOT):
    files=public_files(root);errors=[];markdown=[]
    for path in files:
        rel=path.relative_to(root).as_posix()
        if path.suffix=='.exe':
            if rel!='SETUPGAME.exe':errors.append('Unexpected executable: '+rel)
            continue
        if path.suffix in ('.png','.ico'):
            if rel.startswith('site/assets/') and (root/'docs/assets'/path.name).is_file():
                if path.read_bytes() != (root/'docs/assets'/path.name).read_bytes():
                    errors.append('Stale site image: '+rel)
                continue
            if rel not in {'docs/assets/'+name+'.png' for name in ('interface','world','archipelago','closeup','construction','technology','relations','industry','factories','trade','history','living-planet-logo','models','streaming','network')} and rel!='docs/assets/living-planet.ico':errors.append('Unexpected image: '+rel)
            continue
        if path.suffix=='.otf':
            if rel not in {'localization/fonts/NotoSansCJKsc-Regular.otf','localization/fonts/NotoSansCJKjp-Regular.otf','localization/fonts/NotoSansCJKkr-Regular.otf'}:errors.append('Unexpected font: '+rel)
            continue
        content=path.read_text(encoding='utf-8-sig')
        if re.search(r'(?:gh[pousr]_[A-Za-z0-9]{25,}|github_pat_[A-Za-z0-9_]{25,}|sk-[A-Za-z0-9_-]{25,})',content):errors.append('Possible credential: '+rel)
        if re.search(r'[A-Z]:\\Users\\[^\s"\']+',content):errors.append('Machine-specific user path: '+rel)
        if path.suffix=='.py':
            try:ast.parse(content,filename=rel)
            except SyntaxError as exc:errors.append(str(exc))
        if path.suffix=='.md':markdown.append((path,content))
    for path,content in markdown:
        if content.count('```')%2:errors.append('Unclosed code block: '+path.name)
        for url in re.findall(r'\]\(([^)]+)\)',content):
            if url.startswith(('http:','https:','#','mailto:')):continue
            target=(path.parent/url.split('#')[0]).resolve()
            if not target.is_relative_to(root.resolve()) or not target.is_file():errors.append('Broken local link: '+path.name+' → '+url)
    config=json.loads((root/'config.example.json').read_text(encoding='utf-8'))
    if config.get('api_key') or config.get('model') or config.get('state_models'):errors.append('Example configuration must be neutral and unauthenticated')
    if config.get('saves_directory')!='saves':errors.append('Nonportable save directory')
    if not (root/'docs/index.html').is_file():errors.append('Offline manual missing')
    from planet.localization import CATALOG_CATEGORIES, LANGUAGES
    for language in LANGUAGES:
        for category in CATALOG_CATEGORIES:
            if not (root/'localization'/language/f'{category}.json').is_file():errors.append(f'Missing localization catalog: {language}/{category}.json')
        manual=root/'docs'/'index.html' if language=='ru' else root/'docs'/'i18n'/language/'index.html'
        if not manual.is_file():errors.append(f'Missing offline help page: {language}')
    fonts=('NotoSansCJKsc-Regular.otf','NotoSansCJKjp-Regular.otf','NotoSansCJKkr-Regular.otf')
    for name in fonts:
        if not (root/'localization'/'fonts'/name).is_file():errors.append(f'Missing bundled CJK font: {name}')
    license_path=root/'localization'/'fonts'/'OFL.txt'
    if not license_path.is_file() or 'SIL OPEN FONT LICENSE Version 1.1' not in license_path.read_text(encoding='utf-8'):
        errors.append('Noto CJK SIL Open Font License 1.1 is missing')
    installer=(root/'setup'/'living-planet.iss')
    if installer.is_file():
        source=installer.read_text(encoding='utf-8-sig')
        names=set(re.findall(r'^Name:\s*"([^"]+)";\s*MessagesFile:',source,re.M))
        expected={'ru','en','es','zhCN','ptBR','de','fr','ja','ko','it'}
        if names!=expected:errors.append(f'Installer languages mismatch: expected {sorted(expected)}, found {sorted(names)}')
        for key in ('DesktopTask','ShortcutGroup','LaunchApp'):
            for language in expected:
                if not re.search(rf'^{re.escape(language)}\.{key}=.+$',source,re.M):errors.append(f'Installer message missing: {language}.{key}')
    else:errors.append('Inno Setup script missing')
    report=dict(files=len(files),bytes=sum(p.stat().st_size for p in files),errors=errors)
    if errors:raise ValueError(json.dumps(report,ensure_ascii=False))
    return report

if __name__=='__main__':print(json.dumps(check(),ensure_ascii=False))
