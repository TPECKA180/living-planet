"""Portable public defaults; local configuration is created on first launch."""
import copy
import json
from pathlib import Path
from .localization import DEFAULT_LANGUAGE, LANGUAGES, detect_system_language

DEFAULTS=dict(model_source='local',host='http://127.0.0.1:32124/v1',model='',manager_model='',state_models={},
    api_key='',timeout=600,temperature=.7,context_window=262144,max_tokens=196608,input_tokens=24000,
    context_retry_attempts=8,decision_repair_attempts=3,context_map_cells=2048,context_history=200,
    context_events=150,context_memories=40,context_messages=200,manage_model_context=False,
    strict_state_isolation=False,external_console=True,stream=True,deep_strategy=True,
    review_relations=True,structured_reviews=True,structured_primary=True,decision_compiler=True,
    calibrate_context=True,detect_repetition=True,unified_execution_review=True,
    reflective_learning=True,local_execution=True,local_chronicle=True,compact_prompt=True,reasoning_budget=1024,runtime_patch='8.6.0',gpu_layers=99,local_port=32124,
    response_max_bytes=33554432,saves_directory='saves',manager_every=10,seed=42,states=4,language=DEFAULT_LANGUAGE,
    database='data/planet.sqlite3')

def save_config(root, config):
    """The API key is session-only, including on world and language changes."""
    public = dict(config, api_key='')
    (Path(root)/'config.json').write_text(json.dumps(public, ensure_ascii=False, indent=2), encoding='utf-8')


def load_config(root):
    path=Path(root)/'config.json'
    if not path.exists():
        config=copy.deepcopy(DEFAULTS)
        config['language']=detect_system_language()
        save_config(root, config)
        return config
    try:
        value=json.loads(path.read_text(encoding='utf-8-sig'))
        if not isinstance(value,dict):raise ValueError('config.json должен содержать JSON-объект')
    except (ValueError,UnicodeError) as exc:
        raise ValueError('Не удалось прочитать config.json. Исправьте JSON или переименуйте файл, чтобы создать чистые настройки. Сохранения находятся отдельно в saves.') from exc
    config=copy.deepcopy(DEFAULTS);config.update(value)
    if not value.get('language'):
        config['language']=detect_system_language()
    elif config['language'] not in LANGUAGES:
        config['language']=DEFAULT_LANGUAGE
    return config

def open_help(root, language=None):
    import webbrowser
    docs=Path(root)/'docs'
    translated=docs/'i18n'/str(language or '')/'index.html'
    path=translated if translated.is_file() else docs/'index.html'
    if not path.is_file():return False
    webbrowser.open(path.resolve().as_uri())
    return True
