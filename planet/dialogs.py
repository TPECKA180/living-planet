"""Pygame-only menus: no dependency on Windows' Tcl/Tk installation."""
import copy
import json
import sys
from pathlib import Path

BG=(13,20,27); PANEL=(22,31,40); TEXT=(223,233,237); MUTED=(137,158,169); ACCENT=(92,207,178)


class Dialog:
    def __init__(self,title,size=(1120,820),language='en'):
        import pygame as pg
        self.pg=pg; pg.init()
        root=Path(sys.executable).resolve().parent if getattr(sys,'frozen',False) else Path(__file__).resolve().parents[1]
        from .localization import Localization
        self.i18n=Localization(root,language)
        pg.display.set_caption(title)
        icon=root/('assets/living-planet-logo.png' if getattr(sys,'frozen',False) else 'docs/assets/living-planet-logo.png')
        try:pg.display.set_icon(pg.image.load(str(icon)))
        except (FileNotFoundError,pg.error):pass
        self.screen=pg.display.set_mode(size)
        self.set_fonts()
        self.fields={}; self.active=None; self.buttons=[]; self.notice=''; self.select_all=False
        self.cursor=0

    def set_fonts(self):
        pg=self.pg; font_path=self.i18n.font_path()
        self.font=pg.font.Font(str(font_path),17) if font_path else pg.font.SysFont('segoeui',17)
        self.small=pg.font.Font(str(font_path),14) if font_path else pg.font.SysFont('segoeui',14)
        self.title_font=pg.font.Font(str(font_path),28) if font_path else pg.font.SysFont('segoeui',28,bold=True)
        if font_path:self.title_font.set_bold(True)

    def label(self,text,x,y,color=TEXT,font=None):
        self.screen.blit((font or self.font).render(str(text),True,color),(x,y))

    def panel(self,rect,color=PANEL): self.pg.draw.rect(self.screen,color,rect,border_radius=10)

    def field(self,key,label,value,rect,secret=False):
        self.fields[key]=dict(label=label,value=str(value),rect=self.pg.Rect(rect),secret=secret)

    def button(self,label,rect,action,accent=False):
        self.panel(rect,ACCENT if accent else (36,49,60)); self.label(label,rect[0]+12,rect[1]+9,BG if accent else TEXT,self.small)
        self.buttons.append((self.pg.Rect(rect),action))

    def draw_fields(self):
        pg=self.pg
        for key,f in self.fields.items():
            if f.get('hidden'): continue
            r=f['rect']; self.label(f['label'],r.x,r.y-23,MUTED,self.small)
            self.panel(r,(31,47,55) if key==self.active else (27,38,48))
            clip=r.inflate(-14,-6); self.screen.set_clip(clip)
            value='•'*len(f['value']) if f.get('secret') else f['value']; caret=self.cursor if key==self.active else len(value)
            offset=max(0,self.font.size(value[:caret])[0]-clip.width+8)
            if key==self.active and self.select_all:
                pg.draw.rect(self.screen,(51,101,102),(r.x+8-offset,r.y+6,self.font.size(value)[0],24))
            self.label(value,r.x+8-offset,r.y+7)
            if key==self.active and (pg.time.get_ticks()//500)%2==0:
                x=r.x+8+self.font.size(value[:self.cursor])[0]-offset
                pg.draw.line(self.screen,ACCENT,(x,r.y+7),(x,r.bottom-7),1)
            self.screen.set_clip(None)

    def focus(self,key):
        self.active=key; self.cursor=len(self.fields[key]['value']); self.select_all=False

    def insert(self,text):
        if self.active is None: return
        f=self.fields[self.active]
        if self.select_all: f['value']=''; self.cursor=0; self.select_all=False
        text=text.replace('\n',' ').replace('\r','')
        f['value']=(f['value'][:self.cursor]+text+f['value'][self.cursor:])[:2048]
        self.cursor=min(len(f['value']),self.cursor+len(text))

    def clipboard(self):
        if __import__('os').name=='nt':
            import ctypes
            user=ctypes.windll.user32; kernel=ctypes.windll.kernel32
            user.GetClipboardData.restype=ctypes.c_void_p
            kernel.GlobalLock.argtypes=[ctypes.c_void_p]; kernel.GlobalLock.restype=ctypes.c_void_p
            kernel.GlobalUnlock.argtypes=[ctypes.c_void_p]
            if user.OpenClipboard(None):
                try:
                    handle=user.GetClipboardData(13)
                    if handle:
                        pointer=kernel.GlobalLock(handle)
                        if pointer:
                            try: return ctypes.wstring_at(pointer)
                            finally: kernel.GlobalUnlock(handle)
                finally: user.CloseClipboard()
        return ''

    def events(self):
        pg=self.pg; actions=[]
        for event in pg.event.get():
            if event.type==pg.QUIT: actions.append('cancel')
            elif event.type==pg.MOUSEBUTTONDOWN and event.button==1:
                hit=next((key for key,f in self.fields.items() if not f.get('hidden') and f['rect'].collidepoint(event.pos)),None)
                if hit is not None: self.focus(hit)
                else:
                    action=next((a for rect,a in self.buttons if rect.collidepoint(event.pos)),None)
                    if action: actions.append(action)
            elif event.type==pg.TEXTINPUT: self.insert(event.text)
            elif event.type==pg.KEYDOWN:
                if event.key==pg.K_ESCAPE: actions.append('cancel'); continue
                if event.key==pg.K_TAB:
                    keys=[k for k in self.fields if not self.fields[k].get('hidden')]
                    if keys: self.focus(keys[(keys.index(self.active)+1)%len(keys)] if self.active in keys else keys[0])
                    continue
                if self.active is None: continue
                f=self.fields[self.active]; control=event.mod & pg.KMOD_CTRL
                if control and event.key==pg.K_a: self.select_all=True
                elif control and event.key==pg.K_v: self.insert(self.clipboard())
                elif event.key in (pg.K_BACKSPACE,pg.K_DELETE):
                    if self.select_all: f['value']=''; self.cursor=0; self.select_all=False
                    elif event.key==pg.K_BACKSPACE and self.cursor:
                        f['value']=f['value'][:self.cursor-1]+f['value'][self.cursor:]; self.cursor-=1
                    elif event.key==pg.K_DELETE: f['value']=f['value'][:self.cursor]+f['value'][self.cursor+1:]
                elif event.key==pg.K_LEFT: self.cursor=max(0,self.cursor-1); self.select_all=False
                elif event.key==pg.K_RIGHT: self.cursor=min(len(f['value']),self.cursor+1); self.select_all=False
                elif event.key==pg.K_HOME: self.cursor=0; self.select_all=False
                elif event.key==pg.K_END: self.cursor=len(f['value']); self.select_all=False
        return actions

    def notice_lines(self,y=740):
        words=self.notice.split(); line=''
        for word in words:
            if self.small.size(line+' '+word)[0]>self.screen.get_width()-80 and line:
                self.label(line,34,y,(239,174,91),self.small); y+=20; line=''
            line=(line+' '+word).strip()
        self.label(line,34,y,(239,174,91),self.small)


def edit_settings(app_root,config,screenshot=None):
    from .local_model import LocalModelRuntime
    from .configuration import save_config
    from .localization import LANGUAGES, Localization
    detected=Localization(app_root).language
    selected_language=config.get('language') if config.get('language') in LANGUAGES else detected
    dialog=Dialog(Localization(app_root,selected_language).t('settings.settings_title')+' · Living Planet',(1120,880),selected_language); pg=dialog.pg
    from .network import PROVIDERS, connection, probe
    from concurrent.futures import ThreadPoolExecutor
    runtime=LocalModelRuntime(app_root); models=runtime.models()
    remote = config.get('model_source') == 'remote'
    local_value = config.get('local_model', '') if remote else config.get('model', '')
    t = lambda key: dialog.i18n.t('settings.' + key)
    pending = None
    selected=next((i for i,name in enumerate(models) if name==local_value or Path(name).stem==local_value),0)

    number_fields=[('context_window','context_window',262144),('max_tokens','max_tokens',196608),
                   ('input_tokens','input_tokens',12000),('context_map_cells','map_cells',4096),
                   ('gpu_layers','gpu_layers',99)]
    for i,(key,label,default) in enumerate(number_fields):
        dialog.field(key,dialog.i18n.t('settings.'+label),config.get(key,default),(34+(i%2)*300,226+(i//2)*70,260,38))
    local_limits = config.get('local_limits', {key: config.get(key, default) for key, _, default in number_fields})

    def select_mode(network):
        nonlocal remote
        if network != remote:
            for key, _, default in number_fields:
                field = dialog.fields[key]
                field['value'] = str((config if network else local_limits).get(key, default))
            if network and config.get('model_source') != 'remote':
                dialog.fields['context_window']['value'] = '32768'
                dialog.fields['max_tokens']['value'] = '4096'
                dialog.fields['input_tokens']['value'] = '12000'
        remote = network
        dialog.fields['gpu_layers']['hidden'] = remote
        dialog.active = None
        for key in ('host', 'api_key'):
            dialog.fields.pop(key, None)
        if remote:
            address = config['host'] if config.get('model_source') == 'remote' else 'http://192.168.1.10:11434/v1'
            value = config.get('model', '') if config.get('model_source') == 'remote' else ''
            key = config.get('api_key', '') if config.get('model_source') == 'remote' else ''
            dialog.fields.pop('model', None)
            dialog.field('host', 'IP:port / URL', address, (34,116,580,38))
            dialog.field('model', t('model_id'), value, (34,186,580,38))
            dialog.field('api_key', t('session_key'), key, (34,256,580,38), secret=True)
        else:
            dialog.field('model', t('model_label'), models[selected] if models else t('model_empty'), (34,118,580,38))
        for i, (key, _, _) in enumerate(number_fields):
            dialog.fields[key]['rect'].y = (344 if remote else 226) + (i//2)*70
        dialog.fields = dict(sorted(dialog.fields.items(), key=lambda item:item[1]['rect'].y))
        dialog.notice = '' if remote else t('offline_note' if models else 'missing_model')

    def network_settings():
        fields = dialog.fields
        return connection(fields['host']['value'], fields['model']['value'],
                          fields['api_key']['value'])

    select_mode(remote)

    previous_host = dialog.fields['host']['value'] if remote else None
    console=config.get('external_console',True)
    clock=pg.time.Clock()
    while True:
        actions = dialog.events()
        if remote and previous_host != dialog.fields['host']['value']:
            dialog.fields['api_key']['value'] = ''
            previous_host = dialog.fields['host']['value']
        for action in actions:
            if action=='cancel': return False
            elif action in ('local', 'remote') and (action == 'remote') != remote:
                select_mode(action == 'remote')
                previous_host = dialog.fields['host']['value'] if remote else None
            elif action.startswith('preset:') and remote:
                address = list(PROVIDERS.values())[int(action.split(':')[1])]
                if address != dialog.fields['host']['value']:
                    previous_host = address
                    dialog.fields['host']['value'] = address
                    dialog.fields['api_key']['value'] = ''
                    dialog.fields['model']['value'] = ''
                dialog.focus('model')
            elif action == 'probe' and remote and pending is None:
                try:
                    settings = network_settings()
                    pool = ThreadPoolExecutor(max_workers=1)
                    checked = settings
                    pending = pool.submit(probe, settings)
                    pool.shutdown(wait=False)
                    dialog.notice = t('checking')
                except ValueError as exc:
                    dialog.notice = str(exc)
            elif action=='language':
                codes=list(LANGUAGES); selected_language=codes[(codes.index(selected_language)+1)%len(codes)]
                dialog.i18n.set_language(selected_language)
                dialog.set_fonts()
                pg.display.set_caption(dialog.i18n.t('settings.settings_title')+' · Living Planet')
                labels={'model':'model_label','context_window':'context_window','max_tokens':'max_tokens','input_tokens':'input_tokens','context_map_cells':'map_cells','gpu_layers':'gpu_layers'}
                for key,label in labels.items():dialog.fields[key]['label']=dialog.i18n.t('settings.'+label)
                if remote:
                    dialog.fields['model']['label'] = t('model_id')
                    dialog.fields['api_key']['label'] = t('session_key')
                elif not models:dialog.fields['model']['value']=dialog.i18n.t('settings.model_empty')
                dialog.notice='' if remote else t('offline_note' if models else 'missing_model')
            elif action.startswith('model:'):
                dialog.fields['model']['value']=models[int(action.split(':')[1])]; dialog.focus('model')
            elif action=='console': console=not console
            elif action=='save':
                try:
                    value=dialog.fields['model']['value'].strip()
                    if remote: settings = network_settings()
                    elif not models:value=''
                    elif value not in models: raise ValueError(dialog.i18n.t('settings.invalid_model'))
                    nums={key:int(dialog.fields[key]['value']) for key,_,_ in number_fields}
                    if not 16384<=nums['context_window']<=262144: raise ValueError(dialog.i18n.t('settings.range_context'))
                    if not 1024<=nums['max_tokens']<=1048576: raise ValueError(dialog.i18n.t('settings.range_response'))
                    if not 50<=nums['context_map_cells']<=20000: raise ValueError(dialog.i18n.t('settings.range_cells'))
                    if not 1024<=nums['input_tokens']<=nums['context_window']-2048: raise ValueError(dialog.i18n.t('settings.range_budget'))
                    if not 0<=nums['gpu_layers']<=999: raise ValueError(dialog.i18n.t('settings.range_gpu'))
                    updated=copy.deepcopy(config); updated.update(nums)
                    updated.update(model=value,external_console=console,language=selected_language)
                    if remote:
                        if config.get('model_source') != 'remote':
                            updated['local_model'] = config.get('model', '')
                            updated['local_limits'] = local_limits
                        updated.update(settings)
                        updated['stream'] = True
                    else:
                        updated.pop('local_limits', None)
                        updated.update(model_source='local', api_key='',
                                       host=f"http://127.0.0.1:{updated.get('local_port',32124)}/v1")
                    if any(updated.get(k) != config.get(k) for k in ('model','host','model_source')):
                        updated.update(manager_model='',state_models={},manage_model_context=False,strict_state_isolation=False)
                    save_config(Path(app_root), updated)
                    config.clear(); config.update(updated); return True
                except Exception as exc: dialog.notice=str(exc)
        if pending and pending.done():
            try:
                pending.result()
                if remote and checked == network_settings():
                    dialog.notice = t('probe_ok')
            except Exception as exc:
                if remote:
                    dialog.notice = t('probe_error') + ' ' + str(exc)[:160]
            pending = None
        dialog.screen.fill(BG); dialog.buttons=[]
        dialog.button(t('local_models'), (34,20,280,36), 'local', not remote)
        dialog.button(t('remote_models'), (324,20,290,36), 'remote', remote)
        dialog.button(dialog.i18n.t('settings.language_select')+': '+dialog.i18n.language_name,(680,640,410,34),'language')
        dialog.label(t('remote_note' if remote else 'models_offline'),34,61,TEXT if remote else MUTED,dialog.small)
        dialog.draw_fields()
        dialog.panel((650,94,440,520))
        if remote:
            dialog.label(t('providers'),670,112,ACCENT,dialog.small)
            for i, (name, address) in enumerate(PROVIDERS.items()):
                dialog.button(name, (670,148+i*39,400,34), f'preset:{i}', address==dialog.fields['host']['value'])
            dialog.button(t('checking' if pending else 'probe'),(670,552,400,38),'probe')
        else:
            dialog.label(t('models_found'),670,112,ACCENT,dialog.small)
            for i,model in enumerate(models[:10]):
                dialog.button(model,(670,148+i*39,400,34),f'model:{i}',model==dialog.fields['model']['value'])
            if not models: dialog.label(t('no_gguf'),670,158,MUTED,dialog.small)
        dialog.button(dialog.i18n.t('settings.console_on' if console else 'settings.console_off'),(34,558,300,38),'console',console)
        dialog.label(dialog.i18n.t('settings.console_note'),34,621,MUTED,dialog.small)
        if not remote: dialog.label(t('gpu_note'),34,640,MUTED,dialog.small)
        if not remote: dialog.label(t('restart_note'),34,665,MUTED,dialog.small)
        dialog.notice_lines(710)
        dialog.button(dialog.i18n.t('settings.back'),(34,826,125,36),'cancel')
        dialog.button(dialog.i18n.t('settings.save'),(900,826,190,36),'save',True)
        pg.display.flip()
        if screenshot: pg.image.save(dialog.screen,screenshot); return False
        clock.tick(30)

