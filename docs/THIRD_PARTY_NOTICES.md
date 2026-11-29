# Сторонние компоненты

Windows-сборка включает бинарный runtime [llama.cpp](https://github.com/ggml-org/llama.cpp) версии `b12628` с Vulkan-бэкендом. Исходный проект распространяется по лицензии MIT; копия лицензии находится в установленной папке `runtime/LICENSE-llama.cpp.txt`. В архиве runtime также сохранён `LICENSE-LLVM-OpenMP`.

Интерфейс включает статические гарнитуры Noto Sans CJK SC, JP и KR из [официального репозитория Noto CJK](https://github.com/notofonts/noto-cjk), чтобы корректно отображать упрощённый китайский, японский и корейский языки без установки языковых компонентов Windows. Гарнитуры распространяются по SIL Open Font License 1.1; полный текст лицензии поставляется в `localization/fonts/OFL.txt`.

Веса GGUF-модели пользователь размещает отдельно. GitHub-пакеты Living Planet не содержат модельных весов.
