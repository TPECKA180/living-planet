"""Independent pygame window for one state's private diplomatic perspective."""
from contextlib import closing
import json
import sqlite3
import sys
import time
from pathlib import Path

import pygame as pg

from .console_monitor import parent_alive
from .engine import World
from .modern_catalog import RESOURCE_NAMES

BG=(13,19,26); PANEL=(23,32,42); TEXT=(225,232,232); MUTED=(141,157,164)
GREEN=(92,207,178); RED=(235,126,109); GOLD=(223,178,103)
LABELS=RESOURCE_NAMES
def read_world(path):
    with closing(sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True,timeout=2)) as db:
        row=db.execute('SELECT data FROM snapshot WHERE id=1').fetchone()
    return World.restore(json.loads(row[0]))


class SnapshotReader:
    """Keep read-only connection; SQLite data_version detects actual commits."""
    def __init__(self,path):
        self.db=sqlite3.connect(Path(path).resolve().as_uri()+'?mode=ro',uri=True,timeout=2)
        self.version=None; self.world=None
    def read(self):
        version=self.db.execute('PRAGMA data_version').fetchone()[0]
        if self.world is None or version!=self.version:
            row=self.db.execute('SELECT data FROM snapshot WHERE id=1').fetchone()
            self.world=World.restore(json.loads(row[0])); self.version=version
        return self.world
    def close(self): self.db.close()


class RelationsView:
    def __init__(self,world,sid,language='en'):
        pg.init(); self.screen=pg.display.set_mode((1120,820),pg.RESIZABLE)
        from .localization import Localization,application_root
        self.i18n=Localization(application_root(),language); font_path=self.i18n.font_path()
        self.world=world; self.sid=sid; self.peer=next(s.id for s in world.states if s.id!=sid)
        self.font=pg.font.Font(str(font_path),18) if font_path else pg.font.SysFont('segoeui',18)
        self.small=pg.font.Font(str(font_path),14) if font_path else pg.font.SysFont('segoeui',14)
        self.heading=pg.font.Font(str(font_path),27) if font_path else pg.font.SysFont('segoeui',27,bold=True)
        if font_path:self.heading.set_bold(True)
        self.tab=0; self.scroll=0; self.buttons=[]; self.max_scroll=0
        self.forecast=None; self.forecast_world=None
        pg.display.set_caption(f"{self.i18n.t('interface.app_title')} v8.5.4 · {self.t('relations_title')} · {world.state(sid).name}")

    def t(self,key,**values): return self.i18n.t('game.window.'+key,**values)
    def resource_name(self,key): return self.i18n.t('game.resource.'+str(key),default=RESOURCE_NAMES.get(key,key))

    def text(self,value,x,y,color=TEXT,font=None): self.screen.blit((font or self.font).render(str(value),True,color),(x,y))
    def box(self,rect,color=PANEL): pg.draw.rect(self.screen,color,rect,border_radius=10)
    def wrap(self,value,x,y,width,color=TEXT,font=None):
        font=font or self.font
        for paragraph in str(value).split('\n'):
            line=''
            for word in paragraph.split():
                if line and font.size(line+' '+word)[0]>width:
                    self.text(line,x,y,color,font); y+=font.get_linesize()+4; line=''
                line=(line+' '+word).strip()
            self.text(line,x,y,color,font); y+=font.get_linesize()+4
        return y

    def button(self,label,rect,action,active=False):
        self.box(rect,GREEN if active else (38,50,62)); self.text(label,rect[0]+12,rect[1]+10,BG if active else TEXT,self.small)
        self.buttons.append((pg.Rect(rect),action))

    def draw(self):
        self.buttons=[]; self.screen.fill(BG); width,height=self.screen.get_size()
        state=self.world.state(self.sid); peer=self.world.state(self.peer)
        self.text(f'{state.name} · {self.t("relations_title")}',26,23,state.color,self.heading)
        self.text(self.t('day_assessment',day=self.world.day),28,63,MUTED,self.small)
        for i,other in enumerate(s for s in self.world.states if s.id!=state.id):
            record=self.world.relation(state.id,other.id); y=114+i*104
            self.button(other.name,(26,y,250,92),'peer:'+other.id,other.id==self.peer)
            color=BG if other.id==self.peer else MUTED
            stance=self.t('stance.'+record['stance'])
            self.wrap(f'{self.t("trust_count",trust=record["trust"],count=record["trade_count"])} · {stance}',39,y+44,226,color,self.small)
        x=300; w=width-x-26
        self.box((x,104,w,height-130))
        record=self.world.relation(state.id,peer.id)
        self.text(f'{state.name} → {peer.name}',x+22,122,peer.color,self.heading)
        actual=self.world.conflict_status(state.id,peer.id)
        actual_label=self.t('war') if actual=='ВОЙНА' else self.t('peace')
        self.text(actual_label,x+w-110,130,RED if actual=='ВОЙНА' else GREEN)
        self.text(self.t('trust_count',trust=record['trust'],count=record['trade_count']),x+24,164,MUTED)
        policy_key='window.trade.'+record['trade_policy']
        policy=self.i18n.t('game.'+policy_key)
        self.text(self.t('trade_policy',policy=policy),x+24,195,GOLD)
        if self.world.economic_block(state.id,peer.id): self.text(self.t('embargo'),x+w-126,195,RED)
        for i,key in enumerate(('dossier','economy','chronicle')):
            label=self.t('relations.tab.'+key)
            self.button(label,(x+22+i*150,238,140,37),'tab:'+str(i),self.tab==i)
        content=pg.Rect(x+24,297,w-48,height-352); self.screen.set_clip(content)
        y=content.y-self.scroll
        if self.tab==0:
            for treaty in self.world.vassal_treaties:
                if treaty['status']=='active' and {state.id,peer.id}=={treaty['lord'],treaty['subject']}:
                    y=self.wrap(self.t('vassal_treaty',subject=self.world.state(treaty['subject']).name,percent=treaty['tribute_percent'],lord=self.world.state(treaty['lord']).name,until=treaty['until_day'],paid=treaty['paid_total']),content.x,y,content.width,GOLD,self.small)+18
            y=self.wrap(self.t('section.assessment'),content.x,y,content.width,GREEN,self.small)+9
            y=self.wrap(record['memo'] or self.t('memo_empty'),content.x,y,content.width)+20
            incoming=[m for m in self.world.messages if m['sender']==peer.id and m['recipient'] in (state.id,'all')]
            if incoming:
                y=self.wrap(self.t('section.last_words'),content.x,y,content.width,MUTED,self.small)+7
                y=self.wrap(incoming[-1]['text'][:600],content.x,y,content.width,TEXT,self.small)+18
            y=self.wrap(self.t('section.grievances'),content.x,y,content.width,GOLD,self.small)+9
            if not record['grievances']: y=self.wrap(self.t('grievances_empty'),content.x,y,content.width,MUTED)
            for grievance in reversed(record['grievances']): y=self.wrap(self.t('day_text',day=grievance['day'],text=grievance['text']),content.x,y,content.width)+12
            y+=16
            y=self.wrap(self.t('section.transactions'),content.x,y,content.width,GREEN,self.small)+9
            imports=', '.join(f'{self.resource_name(k)} {v}' for k,v in record['imports'].items()) or '—'
            exports=', '.join(f'{self.resource_name(k)} {v}' for k,v in record['exports'].items()) or '—'
            y=self.wrap(self.t('imports_exports',imports=imports,exports=exports,paid=record['paid'],received=record['received']),content.x,y,content.width,MUTED)
            if record['peace_requested']: y=self.wrap(self.t('peace_proposal'),content.x,y+12,content.width,GOLD)
            for pledge in reversed(self.world.political_context(state)['pledges']):
                if {pledge['sender'],pledge['recipient']}=={state.id,peer.id}:
                    y=self.wrap(self.t('pledge_summary',id=pledge['id'],kind=pledge['kind'],status=pledge['status'],due=pledge['due_day'],delivered=pledge['delivered'],amount=pledge['amount']),content.x,y+12,content.width,GOLD,self.small)
        elif self.tab==1:
            if self.forecast_world is not self.world:
                self.forecast=self.world.economic_forecast(state); self.forecast_world=self.world
            forecast=self.forecast
            y=self.wrap(self.t('section.needs'),content.x,y,content.width,GREEN,self.small)+10
            for key,item in forecast['resources'].items():
                label=self.resource_name(key)
                y=self.wrap(f"{label}: {item['stock']:g} · добыча +{item['production']:g} · содержание −{item['upkeep']:g} · ожидаемый баланс {item['net']:+g}/день",content.x,y,content.width,RED if item['net']<0 else TEXT,self.small)+6
            y+=12
            for offer in self.world.trade_offers:
                if offer['status']=='open' and offer['partner']==state.id and offer['seller']==peer.id:
                    a=self.world.assess_trade(state,offer,forecast)
                    y=self.wrap(self.t('trade_offer_summary',id=offer['id'],amount=offer['amount'],resource=self.resource_name(offer['resource']),total=a['total'],need=self.t('need.'+a['need'])),content.x,y,content.width,GOLD)+6
                    for flag in a['risk_flags']: y=self.wrap(flag,content.x,y,content.width,RED,self.small)+6
            y=self.wrap(forecast['basis'],content.x,y+10,content.width,MUTED,self.small)
        else:
            y=self.wrap(self.t('section.facts'),content.x,y,content.width,GREEN,self.small)+10
            for fact in reversed(record['facts']):
                day=str(fact['day']) if fact['day'] is not None else self.t('unknown_import_day')
                y=self.wrap(self.t('day_text',day=day,text=fact['text']),content.x,y,content.width)+13
            letters=[m for m in self.world.messages if (m['sender']==state.id and m['recipient']==peer.id) or (m['sender']==peer.id and m['recipient'] in (state.id,'all'))]
            y=self.wrap(self.t('section.correspondence'),content.x,y+14,content.width,GOLD,self.small)+10
            for letter in reversed(letters[-30:]): y=self.wrap(self.t('letter_summary',day=letter['day'],sender=self.world.state(letter['sender']).name,text=letter['text']),content.x,y,content.width,TEXT,self.small)+12
        self.max_scroll=max(0,y+self.scroll-content.bottom+12); self.screen.set_clip(None)
        self.text(self.t('footer_relations'),x+24,height-44,MUTED,self.small)
        pg.display.flip()


def main():
    path=Path(sys.argv[1]); sid=sys.argv[2]; parent=int(sys.argv[3])
    reader=SnapshotReader(path)
    language=sys.argv[4] if len(sys.argv)>4 else 'en'
    view=RelationsView(reader.read(),sid,language); clock=pg.time.Clock(); last_refresh=time.monotonic()
    view.draw()
    while parent_alive(parent):
        for event in pg.event.get():
            if event.type==pg.QUIT: reader.close(); pg.quit(); return
            if event.type==pg.VIDEORESIZE: view.screen=pg.display.set_mode((max(1000,event.w),max(700,event.h)),pg.RESIZABLE)
            elif event.type==pg.MOUSEWHEEL: view.scroll=max(0,min(view.max_scroll,view.scroll-event.y*42))
            elif event.type==pg.MOUSEBUTTONDOWN and event.button==1:
                for rect,action in view.buttons:
                    if rect.collidepoint(event.pos):
                        if action.startswith('peer:'): view.peer=action.split(':')[1]
                        else: view.tab=int(action.split(':')[1])
                        view.scroll=0; break
        if time.monotonic()-last_refresh>1.5:
            try: view.world=reader.read()
            except (OSError,ValueError,sqlite3.Error): pass
            last_refresh=time.monotonic()
        view.draw(); clock.tick(20)
    reader.close(); pg.quit()


if __name__=='__main__': main()
