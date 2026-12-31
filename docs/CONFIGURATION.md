# Все параметры конфигурации

Рабочий `config.json` создаётся на первом запуске и игнорируется Git. Значения ниже — чистые настройки 8.6.0 с локальным режимом по умолчанию.

| Ключ | Тип | По умолчанию |
| --- | --- | --- |
| model_source | str | "local" |
| host | str | "http://127.0.0.1:32124/v1" |
| model | str | "" |
| manager_model | str | "" |
| state_models | dict | {} |
| api_key | str | "" |
| timeout | int | 600 |
| temperature | float | 0.7 |
| context_window | int | 262144 |
| max_tokens | int | 196608 |
| input_tokens | int | 24000 |
| context_retry_attempts | int | 8 |
| decision_repair_attempts | int | 3 |
| context_map_cells | int | 2048 |
| context_history | int | 200 |
| context_events | int | 150 |
| context_memories | int | 40 |
| context_messages | int | 200 |
| manage_model_context | bool | false |
| strict_state_isolation | bool | false |
| external_console | bool | true |
| stream | bool | true |
| deep_strategy | bool | true |
| review_relations | bool | true |
| structured_reviews | bool | true |
| structured_primary | bool | true |
| decision_compiler | bool | true |
| calibrate_context | bool | true |
| detect_repetition | bool | true |
| unified_execution_review | bool | true |
| reflective_learning | bool | true |
| local_execution | bool | true |
| local_chronicle | bool | true |
| compact_prompt | bool | true |
| reasoning_budget | int | 1024 |
| runtime_patch | str | "8.6.0" |
| gpu_layers | int | 99 |
| local_port | int | 32124 |
| response_max_bytes | int | 33554432 |
| saves_directory | str | "saves" |
| manager_every | int | 10 |
| seed | int | 42 |
| states | int | 4 |
| language | str | "en" |
| database | str | "data/planet.sqlite3" |

## Связь лимитов

`context_window` — окно локального движка; `input_tokens` — целевой бюджет фактов; `max_tokens` — верхний предел генерации. Уменьшите окно, если модель не помещается в видеопамять или память компьютера. `gpu_layers=0` использует CPU; большее значение переносит больше слоёв на GPU. `local_port` — внутренний loopback-порт, к которому игра подключается автоматически.

## Режимы

В режиме `model_source=local` выберите GGUF из `models`. В режиме `remote` задайте адрес API в `host` и идентификатор в `model`. Ключ вводится в F2 на текущий сеанс. Сервер получает контекст активной страны. `compact_prompt` включает короткую системную инструкцию, а `reasoning_budget` ограничивает длину внутреннего reasoning локальной модели. В запросе участвует до 2 048 видимых клеток, старые мысли, письма и журнальные записи сворачиваются после 10 игровых дней; исходные архивы не изменяются. `external_console` открывает отдельное окно потока только в Windows. `response_max_bytes` ограничивает размер ответа, а не окно контекста. Другие лимиты истории задают объём фактов в запросе, но не срок хранения сохранения.

[Подробно о лимитах и памяти](LIMITS.md).
