# Правила разработки Living Planet

- Считать существующие игровые алгоритмы и баланс исходной основой. Изменять поведение только по явному запросу пользователя.
- Сохранять промпты языковых моделей (LLM), схемы, упаковку контекста, настройки и порядок вызовов. Исправление ошибки по запросу допускается как узкое, документированное исключение.
- Сохранять World единственным источником истины о состоянии мира. Поддерживать формат SQLite версии 6 и импорт из прежних версий.
- Для новых межсистемных вызовов использовать интерфейсы World.systems. Сохранять доступность прежних методов.
- Регистрировать компоненты в planet/systems.py. Инициализация выполняется также при восстановлении сохранённых миров. Не полагаться на реестр, привязанный только к временному клону.
- Добавлять новый контент в существующие каталоги. Не дублировать определения ресурсов, зданий или технологий.
- Для новых команд использовать systems.commands и проверять все предварительные условия до изменения состояния. Регистрацию выполнять при инициализации, в том числе для восстановленных миров.
- Сохранять порядок команд, фазы дня, порядок использования генератора случайных чисел (RNG), обработку ошибок и стоимость платных действий, если пользователь явно не запросил изменения.
- Устаревшие классы-примеси (legacy mixins) по-прежнему используют общие внутренние данные. При архитектурных изменениях сохранять внутренние алгоритмы без изменений. Метаданные владения описывают границу ответственности, но не обеспечивают изоляцию данных или защитную песочницу.
- Предпочитать небольшие модули и тонкие адаптеры. Избегать тяжёлых фреймворков, дублирования состояния, очередей событий и косметических переписываний.
- Не удалять существующие тесты и не перезаписывать пользовательские изменения. Использовать точечные существующие проверки. Не создавать новые большие наборы тестов и не запускать длительные симуляции без запроса.
- Не включать в публичные версии личные сохранения, локальные конфигурации и журналы.
- Кратко фиксировать архитектурные изменения в docs/MODULAR_ARCHITECTURE.md.

## Архив итоговых версий на F:

- Каждую готовую версию Living Planet сохранять в отдельной новой папке прямо в `F:\версии ливнг планет`, например `LivingPlanet-v8.0.1`.
- В папку итоговой версии помещать установщик, переносимый ZIP, распакованное запускаемое приложение, эмблему/иконку, инструкции и заметки релиза; при возможности создавать ярлык с этой иконкой.
- Никогда не удалять, не перемещать и не заменять каталоги предыдущих версий. Для следующего релиза создавать новый каталог с новым номером версии.
- Сборки и временные файлы размещать на F:, а после проверок убирать временные файлы, сохраняя готовые установщик и архив.
- При сборке не копировать личные сохранения, настройки и журналы в публичные пакеты.

## International edition maintenance

- Continue localization work from the public network edition `v8.6.0`; do not use the separate broadcast build `8.6.3` as a source, merge target, or public artifact.
- Keep source, builds, caches and temporary files on F: or its migrated archive on G:.
- Keep internal simulation identifiers, action names, JSON protocol fields, and save-schema keys language-neutral and unchanged.
- Put user-facing text behind stable localization IDs and keep all ten catalogs structurally in sync. Run `python tools/check_localization.py` before packaging.
- A language change is a UI preference only. Do not write it into a world snapshot or restart the simulation/model unless a model setting also changed.
- Do not push commits or tags as a side effect of documentation or localization generation. The existing `gitflic-sync.yml` mirrors all branches and tags on every push; review that behavior before any remote update.
- Build the international Pages portal after `build_site.py` and `build_history.py` with `python tools/build_portal.py`, then run `python tools/check_site.py`. Keep the localized release catalogue, local help, screenshots, and license pages on Pages so ordinary reading never needs the repository website.
- The public catalogue includes the network release 8.6.0. Exclude separate broadcast builds. Link published binary assets directly; when a release has no binary, label the tag archive as source code and do not imply it is a runnable build.
- Release bodies remain in their original published language and are labelled as original notes. Translate the surrounding portal UI into all ten languages; do not silently replace or edit the original release history.

## Obsidian — обязательный маршрут

- Начинай с `%USERPROFILE%\Documents\Obsidian Vault\Living Planet\Маршрутизатор Codex.md`. Выбери только подходящий раздел, профильную заметку и карточку файла в `Код — реестр`.
- Сначала ищи в Obsidian. Если для правки не хватает деталей, читай лишь нужный символ, его вызов и контракт. Не выгружай исходники целиком. Сверяй версию заметки с рабочим деревом.
- Для каждого отслеживаемого файла веди отдельную заметку с путём, назначением, связями и версией. После каждой задачи обновляй затронутые карточки, реестр, маршрут и журнал работы. Не записывай секреты, личные данные или содержимое сохранений.
- Если F: отключён, используй перенесённый архив `G:\типо диск F\версии ливнг планет`. Каждую версию сохраняй отдельно. При публикации от владельца проверь аккаунт TPECKA180 и автора релиза.
