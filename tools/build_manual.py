"""Build offline manuals and the translated README/setup views."""
from pathlib import Path
import html
import re

ROOT = Path(__file__).resolve().parents[1]
VERSION = "8.5.4"
DOCUMENTS = [
    "README.md", "docs/SCREENSHOTS.md", "docs/SETUP.md", "docs/GAME_GUIDE.md",
    "docs/ACTIONS.md", "docs/CATALOGS.md", "docs/CONFIGURATION.md", "docs/LIMITS.md",
    "docs/AI.md", "docs/HISTORY.md", "docs/SAVES.md", "docs/TROUBLESHOOTING.md",
    "docs/ARCHITECTURE.md", "docs/DEVELOPMENT.md", "docs/VALIDATION.md",
    "CHANGELOG.md", "CONTRIBUTING.md",
]
LANGUAGES = {
    "ru": ("Русский", "Полная офлайн-справка", "Поиск: Ctrl+F · работает без интернета", "Руководство проекта", "Установка и запуск", "Дополнительные технические главы доступны в русской полной справке.", "Открыть русскую полную справку"),
    "en": ("English", "Offline help", "Search: Ctrl+F · works without an internet connection", "Project guide", "Setup and launch", "The remaining technical chapters are currently available in the Russian source manual.", "Open the complete Russian manual"),
    "es": ("Español", "Ayuda sin conexión", "Buscar: Ctrl+F · funciona sin conexión a Internet", "Guía del proyecto", "Instalación y ejecución", "Los demás capítulos técnicos están disponibles actualmente en el manual fuente en ruso.", "Abrir el manual completo en ruso"),
    "zh-CN": ("简体中文", "离线帮助", "搜索：Ctrl+F · 无需互联网连接", "项目指南", "安装与启动", "其余技术章节目前仅提供俄语原版。", "打开完整俄语手册"),
    "pt-BR": ("Português do Brasil", "Ajuda offline", "Pesquisar: Ctrl+F · funciona sem conexão com a Internet", "Guia do projeto", "Instalação e inicialização", "Os demais capítulos técnicos estão disponíveis atualmente no manual original em russo.", "Abrir o manual completo em russo"),
    "de": ("Deutsch", "Offline-Hilfe", "Suchen: Strg+F · funktioniert ohne Internetverbindung", "Projektleitfaden", "Installation und Start", "Die übrigen technischen Kapitel sind derzeit im russischen Originalhandbuch verfügbar.", "Vollständiges russisches Handbuch öffnen"),
    "fr": ("Français", "Aide hors ligne", "Rechercher : Ctrl+F · fonctionne sans connexion Internet", "Guide du projet", "Installation et démarrage", "Les autres chapitres techniques sont actuellement disponibles dans le manuel source russe.", "Ouvrir le manuel russe complet"),
    "ja": ("日本語", "オフラインヘルプ", "検索：Ctrl+F · インターネット接続不要", "プロジェクトガイド", "インストールと起動", "その他の技術章は現在、ロシア語の原文マニュアルで利用できます。", "ロシア語の完全版マニュアルを開く"),
    "ko": ("한국어", "오프라인 도움말", "검색: Ctrl+F · 인터넷 연결 없이 사용 가능", "프로젝트 안내", "설치 및 실행", "나머지 기술 장은 현재 러시아어 원본 설명서에서 볼 수 있습니다.", "러시아어 전체 설명서 열기"),
    "it": ("Italiano", "Guida offline", "Cerca: Ctrl+F · funziona senza connessione Internet", "Guida al progetto", "Installazione e avvio", "Gli altri capitoli tecnici sono attualmente disponibili nel manuale originale in russo.", "Apri il manuale completo in russo"),
}

CSS = '''*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:#10171d;color:#dce6e8;font:16px/1.7 system-ui,Segoe UI,sans-serif}aside{position:fixed;width:276px;height:100vh;overflow:auto;padding:24px 20px;border-right:1px solid #2a3b44;background:#131e26}aside b{color:#65d6b3;letter-spacing:.08em}aside a{display:block;margin:12px 0;color:#a9bfc6;font-size:14px;text-decoration:none}aside a:hover,a{color:#72dbc0}main{margin-left:276px;padding:35px 45px;max-width:1380px}section{scroll-margin:24px;margin:0 0 32px;padding:26px 32px;background:#17232c;border:1px solid #2b3c46;border-radius:16px}h1{font-size:32px;line-height:1.25;color:#eef8f5}h2{margin-top:40px;color:#7addc0}h3{margin-top:26px}p,li{max-width:90ch}li{margin:8px 0}code{font:14px/1.7 Consolas,monospace;background:#0e1921;padding:2px 5px;border-radius:4px;color:#b9e9df}pre{padding:18px;overflow:auto;background:#0e1921;border-radius:9px}pre code{padding:0;white-space:pre}img{max-width:100%;border-radius:12px;border:1px solid #344c57}.table{overflow:auto}table{border-collapse:collapse;width:100%;font-size:14px}td,th{padding:11px 13px;border:1px solid #31444e;text-align:left;vertical-align:top}th{background:#21343e;color:#a6ead7}.hint{color:#8fa9b1;font-size:13px}.toolbar{display:flex;justify-content:flex-end;margin-bottom:16px}.toolbar select{background:#21343e;color:#dce6e8;border:1px solid #47606a;border-radius:9px;padding:10px;min-width:180px}.notice{border-left:3px solid #e0b267;padding:10px 16px;background:#222a2d;color:#ead6af}@media(max-width:850px){aside{position:relative;width:auto;height:auto;padding:20px}aside a{display:inline-block;margin:8px 12px 0 0}main{margin:0;padding:12px}section{padding:18px}h1{font-size:26px}.toolbar{justify-content:flex-start}}@media print{aside,.toolbar{display:none}main{margin:0;padding:0;max-width:none}body,section{background:white;color:black}section{border:0;break-after:page}h1,h2,h3,a{color:black}pre,code{white-space:pre-wrap;background:#eee;color:black}table{font-size:10px}}'''


def inline(text):
    text = html.escape(text)

    def link(match):
        image, label, url = match.groups()
        url = html.unescape(url)
        if image:
            return f'<img alt="{label}" src="{html.escape(url, quote=True)}">'
        if url.endswith(".md") and Path(url).name.lower() in {Path(x).name.lower() for x in DOCUMENTS}:
            url = "#doc-" + Path(url).stem
        return f'<a href="{html.escape(url, quote=True)}">{label}</a>'

    text = re.sub(r'(!?)\[([^\]]+)\]\(([^)]+)\)', link, text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    return re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)


def route_language_links(source, page_language):
    def rewrite(match):
        label, url = match.groups()
        code_match = re.search(r'(?:docs/i18n/|\.\./)([a-z]{2}(?:-[A-Z]{2})?)/README\.md$', url)
        if code_match:
            code = code_match.group(1)
        elif url in ("README.md", "../../../README.md", "../../README.md"):
            code = "ru"
        else:
            return match.group(0)
        if page_language == "ru":
            target = "#doc-README" if code == "ru" else f"i18n/{code}/index.html"
        else:
            target = "../../index.html" if code == "ru" else f"../{code}/index.html"
        return f'[{label}]({target})'
    return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', rewrite, source)


def render(source):
    result, paragraph, code, table, listing = [], [], None, [], False

    def flush():
        nonlocal listing
        if paragraph:
            result.append('<p>' + inline(' '.join(paragraph)) + '</p>')
            paragraph.clear()
        if table:
            rows = [x for x in table if not re.match(r'^\|[\s:|-]+\|$', x)]
            result.append('<div class="table"><table>')
            for i, row in enumerate(rows):
                tag = 'th' if i == 0 else 'td'
                result.append('<tr>' + ''.join(f'<{tag}>{inline(c.strip())}</{tag}>' for c in row.strip('|').split('|')) + '</tr>')
            result.append('</table></div>')
            table.clear()
        if listing:
            result.append('</ul>')
            listing = False

    for line in source.splitlines():
        if line.startswith('```'):
            if code is None:
                flush(); code = []
            else:
                result.append('<pre><code>' + html.escape('\n'.join(code)) + '</code></pre>'); code = None
            continue
        if code is not None:
            code.append(line); continue
        if line.startswith('|'):
            if paragraph:
                result.append('<p>' + inline(' '.join(paragraph)) + '</p>'); paragraph.clear()
            table.append(line); continue
        if table:
            flush()
        if not line.strip():
            flush(); continue
        if line.startswith('#'):
            flush(); level = len(line) - len(line.lstrip('#'))
            result.append(f'<h{min(6, level)}>' + inline(line.lstrip('# ')) + f'</h{min(6, level)}>'); continue
        match = re.match(r'^(?:- |\d+\. )(.*)', line)
        if match:
            if paragraph:
                result.append('<p>' + inline(' '.join(paragraph)) + '</p>'); paragraph.clear()
            if not listing:
                result.append('<ul>'); listing = True
            result.append('<li>' + inline(match[1]) + '</li>'); continue
        paragraph.append(line)
    flush()
    return '\n'.join(result)


def page(language, sections, links, title, help_label, search_label, notice=""):
    label = LANGUAGES[language][0]
    options = ''.join(f'<option value="{code}"{" selected" if code == language else ""}>{html.escape(name)}</option>' for code, (name, *_rest) in LANGUAGES.items())
    switch = f'<div class="toolbar"><label><span class="hint">{html.escape(help_label)} · </span><select id="manual-language" aria-label="{html.escape(help_label)}">{options}</select></label></div>'
    notice_html = f'<p class="notice">{html.escape(notice)}</p>' if notice else ""
    aside = f'<b>LIVING PLANET / {VERSION}</b><p class="hint">{html.escape(help_label)}<br>{html.escape(search_label)}</p>' + ''.join(links)
    if language == "ru":
        script = """<script>document.getElementById('manual-language').addEventListener('change',e=>{location.href=e.target.value==='ru'?'index.html':'i18n/'+e.target.value+'/index.html'});</script>"""
    else:
        script = """<script>document.getElementById('manual-language').addEventListener('change',e=>{location.href=e.target.value==='ru'?'../../index.html':'../'+e.target.value+'/index.html'});</script>"""
    return '<!doctype html><html lang="' + language + '"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + html.escape(title) + '</title><style>' + CSS + '</style></head><body><aside>' + aside + '</aside><main>' + switch + notice_html + ''.join(sections) + '</main>' + script + '</body></html>'


def generate():
    full_sections, full_links = [], []
    for rel in DOCUMENTS:
        source = route_language_links((ROOT / rel).read_text(encoding='utf-8'), "ru")
        stem = Path(rel).stem
        title = source.splitlines()[0].lstrip('# ')
        full_links.append(f'<a href="#doc-{stem}">{html.escape(title)}</a>')
        full_sections.append(f'<section id="doc-{stem}">{render(source)}</section>')
    ru = LANGUAGES['ru']
    root_page = page('ru', full_sections, full_links, f'Живая планета {VERSION} · {ru[1]}', ru[1], ru[2])
    (ROOT / 'docs/index.html').write_text(root_page, encoding='utf-8', newline='\r\n')

    for language, strings in LANGUAGES.items():
        if language == 'ru':
            continue
        sections, links = [], []
        for filename, key, title in (("README.md", "README", strings[3]), ("SETUP.md", "SETUP", strings[4])):
            source_path = ROOT / 'docs' / 'i18n' / language / filename
            source = route_language_links(source_path.read_text(encoding='utf-8'), language)
            links.append(f'<a href="#doc-{key}">{html.escape(title)}</a>')
            sections.append(f'<section id="doc-{key}">{render(source)}</section>')
        notice = strings[5] + ' ' + strings[6]
        target = ROOT / 'docs' / 'i18n' / language / 'index.html'
        target.write_text(page(language, sections, links, f'Living Planet {VERSION} · {strings[1]}', strings[1], strings[2], notice), encoding='utf-8')
    return sum(p.stat().st_size for p in [ROOT / 'docs/index.html', *[ROOT / 'docs/i18n' / lang / 'index.html' for lang in LANGUAGES if lang != 'ru']])


if __name__ == '__main__':
    print('Offline multilingual manual bytes:', generate())
