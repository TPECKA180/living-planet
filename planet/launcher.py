import json
import secrets
from pathlib import Path

from .dialogs import ACCENT, BG, MUTED, Dialog
from .saves import WorldLibrary, WorldLock


def choose_world(app_root,config,screenshot=None):
    app_root=Path(app_root)
    from .localization import LANGUAGES, Localization
    detected=Localization(app_root).language
    selected_language=config.get('language') if config.get('language') in LANGUAGES else detected
    dialog=Dialog(Localization(app_root,selected_language).t('interface.app_title')+' · v8.5.4',(1120,820),selected_language); pg=dialog.pg
    path=Path(config.get('saves_directory','saves'))
    if not path.is_absolute(): path=app_root/path
    dialog.field('directory',dialog.i18n.t('launcher.directory'),str(path.resolve()),(34,108,850,36))
    default_world_name=dialog.i18n.t('launcher.new_planet')
    dialog.field('name',dialog.i18n.t('launcher.world_name'),default_world_name,(730,238,350,36))
    dialog.field('count',dialog.i18n.t('launcher.state_count'),config.get('states',4),(730,308,350,36))
    dialog.field('seed',dialog.i18n.t('launcher.seed'),secrets.randbelow(2**31),(730,378,350,36))
    legacy_path=app_root/config.get('database','data/planet.sqlite3')
    dialog.field('import',dialog.i18n.t('launcher.import_path'),str(legacy_path.resolve()),(34,642,850,36))
    entries=[]; selected=0; scroll=0;map_mode='normal'
    library=WorldLibrary(path,config)
    def refresh():
        nonlocal entries,selected,scroll
        entries=library.entries(); selected=0; scroll=0
        if legacy_path.is_file() and str(legacy_path.resolve()) not in {entry.get('import_source') for entry in entries}:
            entries.append(dict(name=dialog.i18n.t('launcher.legacy_world'),day='?',states='?',legacy=str(legacy_path)))
    refresh()
    dialog.notice=dialog.i18n.t('launcher.welcome_note')
    clock=pg.time.Clock()
    def finish(chosen):
        world,store=chosen; lock=WorldLock(store.path.parent)
        try:
            config['saves_directory']=str(library.root); config['states']=len(world.states)
            (app_root/'config.json').write_text(json.dumps(config,ensure_ascii=False,indent=2),encoding='utf-8')
        except Exception: lock.close(); raise
        store.session_lock=lock; pg.quit(); return chosen
    while True:
        for action in dialog.events():
            if action=='cancel': pg.quit(); return None
            try:
                if action=='language':
                    codes=list(LANGUAGES); selected_language=codes[(codes.index(selected_language)+1)%len(codes)]
                    config['language']=selected_language; dialog.i18n.set_language(selected_language)
                    dialog.set_fonts()
                    dialog.pg.display.set_caption(dialog.i18n.t('interface.app_title')+' · v8.5.4')
                    labels={'directory':'directory','name':'world_name','count':'state_count','seed':'seed','import':'import_path'}
                    for key,label in labels.items():dialog.fields[key]['label']=dialog.i18n.t('launcher.'+label)
                    if dialog.fields['name']['value']==default_world_name:
                        default_world_name=dialog.i18n.t('launcher.new_planet')
                        dialog.fields['name']['value']=default_world_name
                    for entry in entries:
                        if entry.get('legacy'):
                            entry['name']=dialog.i18n.t('launcher.legacy_world')
                    dialog.notice=dialog.i18n.t('launcher.welcome_note')
                    (app_root/'config.json').write_text(json.dumps(config,ensure_ascii=False,indent=2),encoding='utf-8')
                elif action=='directory':
                    library=WorldLibrary(dialog.fields['directory']['value'].strip(),config); refresh()
                    dialog.notice=dialog.i18n.t('launcher.folder_selected',path=library.root)
                elif action.startswith('select:'): selected=int(action.split(':')[1])
                elif action=='up': scroll=max(0,scroll-1)
                elif action=='down': scroll=min(max(0,len(entries)-6),scroll+1)
                elif action=='load':
                    if not entries: raise ValueError(dialog.i18n.t('launcher.no_saves'))
                    entry=entries[selected]
                    chosen=library.import_legacy(entry['legacy']) if 'legacy' in entry else library.load(entry['folder'])
                    return finish(chosen)
                elif action=='new':
                    chosen=library.create(dialog.fields['name']['value'],int(dialog.fields['count']['value']),int(dialog.fields['seed']['value']),map_mode=map_mode)
                    return finish(chosen)
                elif action.startswith('mode:'):
                    map_mode=action.split(':',1)[1]
                    dialog.notice=dialog.i18n.t('launcher.archipelago_note' if map_mode=='archipelago' else 'launcher.normal_note')
                elif action=='import':
                    library.import_legacy(dialog.fields['import']['value'].strip()); refresh()
                    dialog.notice=dialog.i18n.t('launcher.imported')
                elif action=='settings':
                    from .dialogs import edit_settings
                    edit_settings(app_root,config)
                    dialog.screen=pg.display.set_mode((1120,820))
                    dialog.notice=dialog.i18n.t('launcher.model_saved')
                elif action=='help':
                    from .configuration import open_help
                    open_help(app_root,selected_language)
            except Exception as exc: dialog.notice=str(exc)
        dialog.screen.fill(BG); dialog.buttons=[]
        dialog.label(dialog.i18n.t('interface.app_title').upper(),34,23,font=dialog.title_font)
        dialog.label(dialog.i18n.t('launcher.choose_history'),34,61,MUTED,dialog.small)
        dialog.button(dialog.i18n.t('settings.language_select')+': '+dialog.i18n.language_name,(730,69,350,31),'language')
        dialog.button(dialog.i18n.t('launcher.models'),(730,25,150,35),'settings')
        dialog.button(dialog.i18n.t('launcher.help'),(900,25,180,35),'help')
        dialog.draw_fields()
        dialog.button(dialog.i18n.t('launcher.apply_folder'),(904,108,176,36),'directory')
        dialog.panel((34,180,654,366))
        dialog.label(dialog.i18n.t('launcher.saved_worlds').upper(),50,196,ACCENT,dialog.small)
        for row,entry in enumerate(entries[scroll:scroll+6]):
            index=scroll+row; y=228+row*49
            day=entry.get('day',0)
            completed=entry.get('completed_days',day-int(entry.get('phase','idle')!='idle') if isinstance(day,int) else '?')
            stage=dialog.i18n.t('launcher.decisions',cursor=entry.get('cursor',0),total=entry.get('states',4)) if entry.get('phase')=='planning' else dialog.i18n.t('launcher.ready')
            label=dialog.i18n.t('launcher.save_row',name=entry['name'][:23],days=completed,day=day,stage=stage)
            dialog.button(label,(50,y,620,41),f'select:{index}',index==selected)
        if not entries: dialog.label(dialog.i18n.t('launcher.empty_saves'),50,254,MUTED)
        dialog.label(dialog.i18n.t('launcher.new_world').upper(),730,190,ACCENT,dialog.small)
        dialog.button(dialog.i18n.t('launcher.normal'),(730,430,165,36),'mode:normal',map_mode=='normal')
        dialog.button(dialog.i18n.t('launcher.archipelago'),(909,430,171,36),'mode:archipelago',map_mode=='archipelago')
        dialog.button(dialog.i18n.t('launcher.create'),(730,480,350,42),'new',True)
        dialog.button(dialog.i18n.t('launcher.load'),(34,560,230,38),'load',True)
        dialog.button(dialog.i18n.t('launcher.up'),(470,560,100,38),'up')
        dialog.button(dialog.i18n.t('launcher.down'),(580,560,108,38),'down')
        dialog.button(dialog.i18n.t('launcher.import'),(904,642,176,36),'import')
        dialog.notice_lines(707)
        dialog.label(dialog.i18n.t('launcher.save_details'),34,777,MUTED,dialog.small)
        pg.display.flip()
        if screenshot: pg.image.save(dialog.screen,screenshot); pg.quit(); return None
        clock.tick(30)
