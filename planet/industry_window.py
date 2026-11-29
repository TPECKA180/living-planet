"""Independent, read-only, live economy window opened by «Расширить»."""
import sys,time,sqlite3
from pathlib import Path
import pygame as pg
from .relations_window import RelationsView,SnapshotReader,BG,PANEL,TEXT,MUTED,GREEN,RED,GOLD
from .console_monitor import parent_alive
from .modern_catalog import RESOURCE_NAMES,BUILDINGS,UNITS


STATUS_KEYS=dict(stable='stable',critical='critical',deficit='deficit',bottleneck='bottleneck',low_reserve='low_reserve',no_production='no_production',labor='labor',technology='technology',mothballed='mothballed')

def amounts(values): return ', '.join(f'{RESOURCE_NAMES.get(k,k)} {v:g}' for k,v in values.items() if v) or '—'


class IndustryView(RelationsView):
    def amounts(self,values): return ', '.join(f'{self.resource_name(k)} {v:g}' for k,v in values.items() if v) or '—'
    def __init__(self,world,sid,language='en'):
        super().__init__(world,sid,language); self.screen=pg.display.set_mode((1280,900),pg.RESIZABLE)
        self.cached_world=None; self.cache={}
        title=self.t('industry_title',era=world.era_for(world.state(sid)))
        pg.display.set_caption(f'{self.i18n.t("interface.app_title")} 8.5.4 · {title} · '+world.state(sid).name)
    def draw(self):
        w=self.world; state=w.state(self.sid); width,height=self.screen.get_size(); self.buttons=[]; self.screen.fill(BG)
        if self.cached_world is not w: self.cache={}; self.cached_world=w
        if 'forecast' not in self.cache: self.cache['forecast']=w.economic_forecast(state)
        forecast=self.cache['forecast']; era=w.era_for(state)
        self.text(state.name+' · '+self.t('industry_title',era=era),28,22,state.color,self.heading)
        self.text(self.t('day_record',day=w.day),30,63,MUTED,self.small)
        if era==2:
            plan=forecast['industry']; capacity=sum(w.population_capacity(state,w.cell(p)) for p in w.positions(state.id))
            self.text(self.t('population_stats',population=plan['population'],capacity=capacity,workers=plan['workforce'],idle=plan['idle_workers'],unrest=state.modern.get('unrest',0),debt=state.modern.get('debt',0)),30,91,GOLD,self.small)
        else: self.text(self.t('era2_locked'),30,91,GOLD,self.small)
        tab_width=(width-56)//6
        for i,key in enumerate(('resources','factories','technologies','army','pacts','deals')): self.button(self.t('tab.'+key),(28+i*tab_width,126,tab_width-10,37),'tab:'+str(i),self.tab==i)
        content=pg.Rect(28,182,width-56,height-225); self.box(content); self.screen.set_clip(content.inflate(-18,-14)); x=content.x+16; y=content.y+16-self.scroll; rw=content.width-32
        if self.tab==0:
            for key,item in forecast['resources'].items():
                color=RED if item['status'] in ('critical','deficit','bottleneck') else GREEN
                self.text(self.resource_name(key),x,y,TEXT); self.text(f'{item["stock"]:,.1f}',x+265,y,TEXT)
                self.text(f'{item["net"]:+,.1f} '+self.t('per_day'),x+455,y,color); self.text(self.t('reserve_days',days='∞' if item['runway_days'] is None else item['runway_days']),x+700,y,color,self.small)
                status=self.t('status.'+STATUS_KEYS.get(item['status'],item['status']))
                y=self.wrap(self.t('production_line',production=item['production'],upkeep=item['upkeep'],reserve=item['reserve'],status=status)+(f' · {self.t("unmet_demand",amount=item["unmet_demand"])}' if item.get('unmet_demand') else '')+(f' · {self.t("pact_net",amount=item["signed_pact_net"])}' if item.get('signed_pact_net') else ''),x,y+28,rw,MUTED,self.small)+19
        elif self.tab==1:
            if era==2:
                for row in forecast['industry']['buildings']:
                    y=self.wrap(f'{row["name"]} · {row["cell"]} · уровень {row["level"]} · мощность {row["utilization"]*100:.0f}% · рабочие {row["assigned"]}/{row["workers"]}',x,y,rw,GREEN if not row['bottlenecks'] else GOLD)+5
                    y=self.wrap(self.t('inputs_day')+' '+self.amounts(row['inputs'])+'\n'+self.t('outputs_day')+' '+self.amounts(row['outputs'])+'\n'+self.t('constraints')+' '+(', '.join(self.resource_name(k) for k in row['bottlenecks']) or self.t('none')),x,y,rw,MUTED,self.small)+22
                y=self.wrap(self.t('projects_available'),x,y+10,rw,GOLD)+15
                if 'projects' not in self.cache: self.cache['projects']=w.modern_construction(state)
                for p in self.cache['projects']:
                    y=self.wrap(f'{p["name"]} · {p["cell"]} · рабочих {p["required_workers"]} · мест {p["capacity"]}',x,y,rw,GREEN)+4
                    y=self.wrap(self.t('construction_cost')+' '+self.amounts(p['cost'])+'\n'+self.t('inputs_day')+' '+self.amounts(p['daily_inputs'])+'\n'+self.t('outputs_day')+' '+self.amounts(p['daily_gain']),x,y,rw,MUTED,self.small)+20
            else: y=self.wrap(self.t('industry_locked_text'),x,y,rw,GOLD)
        elif self.tab==2:
            for t in w.research_catalog(state):
                y=self.wrap(t['name']+' · '+(self.t('researched') if t['researched'] else self.t('available') if t['available'] else self.t('locked_status')),x,y,rw,GREEN if t['researched'] else GOLD)+4
                y=self.wrap(self.t('price')+' '+self.amounts(t.get('cost',{k:t[k] for k in ('money','science','matter')}))+'\n'+self.t('requirements')+' '+(', '.join(t['requires']) or self.t('none'))+(('\n'+self.t('special_site')+' '+t['site']) if t.get('site') else '')+'\n'+t['effect'],x,y,rw,MUTED,self.small)+20
        elif self.tab==3:
            if era==2:
                for key,info in UNITS.items():
                    status=self.t('available') if info['tech'] in state.tech else self.t('requires_technology',technology=info['tech'])
                    y=self.wrap(self.t('unit_summary',name=info['name'],status=status,strength=info['strength'],range=info.get('range',1)),x,y,rw,GREEN)+4
                    y=self.wrap(self.t('unit_economy',crew=info['crew'],hire=info['money']*15,money=info['money'],steel=info['steel'],weapons=info['weapons'],weapon=self.resource_name(info['weapon']),fuel=info['fuel']),x,y,rw,MUTED,self.small)+18
                for u in w.units:
                    if u['owner']==state.id and u['type'] in UNITS: y=self.wrap(self.t('unit_instance',id=u['id'],name=UNITS[u['type']]['name'],cell=u['cell'],strength=w.effective_strength(u),supply=u.get('supply_ratio',1)*100),x,y,rw,GOLD)+10
                y=self.wrap(self.t('missile_program'),x,y+14,rw,TEXT)
            else: y=self.wrap(self.t('modern_units_locked'),x,y,rw,GOLD)
        elif self.tab==4:
            for p in w.supply_context(state):
                y=self.wrap(f'Пакт #{p["id"]} · {w.state(p["seller"]).name} → {w.state(p["partner"]).name} · {dict(open="предложен",active="действует",cancelled="расторгнут",completed="завершён",expired="истёк").get(p["status"],p["status"])}',x,y,rw,GREEN)+4
                y=self.wrap(f'{p["amount"]:,} {RESOURCE_NAMES[p["resource"]]}/день · {p["daily_payment"]:,.1f} денег/день · полное обязательство {p["total_commitment"]:,.1f}\nШтраф {p["penalty"]:,.1f} · осталось {p["remaining_days"]} дней · срывов {p["defaults"]} · оплачено {p["paid"]:,.1f}\n'+p['warning'],x,y,rw,MUTED,self.small)+22
            for claim in state.modern.get('claims',[]): y=self.wrap(f'Договорной долг {w.state(claim["creditor"]).name}: {claim["amount"]:,.1f} денег · пакт #{claim["pact_id"]}',x,y,rw,RED)+15
            y=self.wrap('Пакт работает только после согласия покупателя; поставки идут со следующего дня до промышленного производства. Обещанный доход не гарантирован. Неоплаченная часть поставки не появляется из ничего. Срыв и досрочный выход могут создать штрафы и долговую зависимость.',x,y+12,rw,GOLD)
        else:
            commerce=w.commerce_context(state)
            statuses={key:self.t('deal_status.'+key) for key in ('open','awaiting_delivery','fulfilled','settled_late','repudiated','defaulted','expired','cancelled','closed_defeat')}
            modes={key:self.t('deal_mode.'+key) for key in ('secure','advance','credit')}
            y=self.wrap(self.t('contract_transfers_heading'),x,y,rw,GOLD)+15
            for deal in reversed(commerce['exchanges']):
                y=self.wrap(f"Обмен #{deal['id']} · {modes[deal['mode']]} · {statuses.get(deal['status'],deal['status'])}",x,y,rw,GREEN)+5
                y=self.wrap(f"{w.state(deal['seller']).name}: {self.amounts(deal['give'])}\n{w.state(deal['partner']).name}: {self.amounts(deal['receive'])}\n{self.t('outstanding')}: {self.amounts(deal.get('owed',{})) if deal['status'] in ('awaiting_delivery','defaulted','repudiated') else self.t('none')} · {self.t('due_day',day=deal.get('due_day','—'))}\n{self.t('receipts')}: {deal['receipt_ids']}",x,y,rw,MUTED,self.small)+20
            for offer in commerce['incoming_trade_offers']:
                y=self.wrap(self.t('incoming_offer_summary',id=offer['id'],amount=offer['amount'],resource=self.resource_name(offer['resource']),price=offer['amount']*offer['price'],state=state.name),x,y,rw,GOLD)+18
            y=self.wrap(self.t('receipts_heading'),x,y+12,rw,GREEN)+15
            for receipt in reversed(commerce['receipts']):
                y=self.wrap(f"#{receipt['id']} · {self.t('day_number',day=receipt['day'])} · {w.state(receipt['sender']).name} → {w.state(receipt['recipient']).name}: {self.amounts(receipt['resources'])}",x,y,rw,TEXT)+5
                own=receipt['balances'].get(state.id,{})
                y=self.wrap(self.t('our_balance',balance=', '.join(f"{self.resource_name(k)} {v['before']:g} → {v['after']:g}" for k,v in own.items())),x,y,rw,MUTED,self.small)+18
            y=self.wrap(self.t('advance_credit_warning'),x,y+12,rw,GOLD)
        self.max_scroll=max(0,y+self.scroll-content.bottom+22); self.screen.set_clip(None)
        self.text(self.t('footer_industry'),30,height-30,MUTED,self.small); pg.display.flip()


def main():
    reader=SnapshotReader(Path(sys.argv[1])); language=sys.argv[4] if len(sys.argv)>4 else 'en'; view=IndustryView(reader.read(),sys.argv[2],language); parent=int(sys.argv[3]); clock=pg.time.Clock(); last=0
    try:
        while parent_alive(parent):
            for event in pg.event.get():
                if event.type==pg.QUIT: return
                if event.type==pg.VIDEORESIZE: view.screen=pg.display.set_mode((max(1050,event.w),max(650,event.h)),pg.RESIZABLE)
                elif event.type==pg.MOUSEWHEEL: view.scroll=max(0,min(view.max_scroll,view.scroll-event.y*48))
                elif event.type==pg.MOUSEBUTTONDOWN and event.button==1:
                    for rect,action in view.buttons:
                        if rect.collidepoint(event.pos): view.tab=int(action.split(':')[1]); view.scroll=0; break
            if time.monotonic()-last>1.5:
                try: view.world=reader.read()
                except (OSError,ValueError,sqlite3.Error): pass
                last=time.monotonic()
            view.draw(); clock.tick(15)
    finally: reader.close(); pg.quit()

if __name__=='__main__': main()
