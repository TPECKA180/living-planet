from pathlib import Path
import subprocess,json,html
root=Path(__file__).resolve().parents[1];site=root/'site'
langs={
'ru':('История коммитов','Поиск по SHA, автору и тексту','Автор','От','До','Найти SHA, автора или текст','Назад','Дальше','из','Показано оригинальное описание коммита. Переводы истории подготовлены не полностью.'),
'en':('Commit history','Search SHA, author, and message','Author','From','To','Search SHA, author, or message','Previous','Next','of','Original commit messages are shown. History translations are not complete.'),
'es':('Historial de commits','Buscar por SHA, autor y mensaje','Autor','Desde','Hasta','Buscar SHA, autor o mensaje','Anterior','Siguiente','de','Se muestran los mensajes originales. Las traducciones del historial aún no están completas.'),
'zh-CN':('提交历史','按 SHA、作者和说明搜索','作者','起始日期','结束日期','搜索 SHA、作者或说明','上一页','下一页','共','当前显示原始提交说明，历史翻译尚未完成。'),
'pt-BR':('Histórico de commits','Buscar por SHA, autor e mensagem','Autor','De','Até','Buscar SHA, autor ou mensagem','Anterior','Próxima','de','As mensagens originais são exibidas. As traduções do histórico ainda não estão completas.'),
'de':('Commit-Verlauf','Nach SHA, Autor und Nachricht suchen','Autor','Von','Bis','SHA, Autor oder Nachricht suchen','Zurück','Weiter','von','Die ursprünglichen Commit-Nachrichten werden angezeigt. Die Übersetzungen der Historie sind noch nicht vollständig.'),
'fr':('Historique des commits','Rechercher par SHA, auteur et message','Auteur','Du','Au','Rechercher SHA, auteur ou message','Précédent','Suivant','sur','Les messages de commit d’origine sont affichés. Les traductions de l’historique ne sont pas terminées.'),
'ja':('コミット履歴','SHA、作者、メッセージを検索','作者','開始日','終了日','SHA、作者、メッセージを検索','前へ','次へ','件中','コミットの原文を表示しています。履歴の翻訳は未完了です。'),
'ko':('커밋 기록','SHA, 작성자, 메시지 검색','작성자','시작일','종료일','SHA, 작성자 또는 메시지 검색','이전','다음','중','커밋 원문을 표시합니다. 기록 번역은 아직 완료되지 않았습니다.'),
'it':('Cronologia commit','Cerca per SHA, autore e messaggio','Autore','Da','A','Cerca SHA, autore o messaggio','Precedente','Successiva','di','Sono mostrati i messaggi originali. Le traduzioni della cronologia non sono complete.')}
raw=subprocess.check_output(['git','-C',str(root),'log','--format=%H%x1f%an%x1f%aI%x1f%s%x1f%b%x1e'],text=True,encoding='utf-8')
items=[]
for rec in raw.split('\x1e'):
 if not rec.strip():continue
 cols=rec.strip('\r\n').split('\x1f',4)
 if len(cols)>=4:items.append(dict(sha=cols[0],author=cols[1],date=cols[2],subject=cols[3],body=cols[4].strip() if len(cols)>4 else ''))
(site/'history.json').write_text(json.dumps(items,ensure_ascii=False,separators=(',',':')),encoding='utf-8')
for lang,t in langs.items():
 title,subtitle,author,fromdate,todate,search,prev,nxt,of,notice=t
 alts=''.join(f'<link rel="alternate" hreflang="{k}" href="https://tpecka180.github.io/living-planet/{k}/history.html">' for k in langs)
 page=f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · Living Planet</title><meta name="description" content="{html.escape(subtitle,quote=True)}"><meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)} · Living Planet"><meta property="og:description" content="{html.escape(subtitle,quote=True)}"><meta property="og:url" content="https://tpecka180.github.io/living-planet/{lang}/history.html"><link rel="canonical" href="https://tpecka180.github.io/living-planet/{lang}/history.html">{alts}<link rel="alternate" hreflang="x-default" href="https://tpecka180.github.io/living-planet/en/history.html"><link rel="stylesheet" href="../styles.css"></head><body><header><a class="brand" href="./">LIVING PLANET</a><select class="lang" aria-label="Language"></select></header><main><section class="hero"><div class="eyebrow">8.5.4 · GIT HISTORY</div><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p><div class="status">{html.escape(notice)}</div><div class="filters"><input id="q" type="search" placeholder="{html.escape(search,quote=True)}"><select id="authors"><option value="">{html.escape(author)}</option></select><label>{html.escape(fromdate)} <input id="from" type="date"></label><label>{html.escape(todate)} <input id="to" type="date"></label></div><p id="count" aria-live="polite"></p><div id="results" class="history-list"></div><nav class="pager"><button id="prev">{html.escape(prev)}</button><span id="page"></span><button id="next">{html.escape(nxt)}</button></nav></section></main><footer><a href="./">Living Planet</a> · TPECKA180 (ТРЕСКА180)</footer><script src="../portal.js"></script><script src="../history.js"></script></body></html>'''
 (site/lang/'history.html').write_text(page,encoding='utf-8')
print(f'Exported {len(items)} original commit records; SHA, authors, and dates preserved.')
