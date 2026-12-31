Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — autonomous AI civilizations

**Local language models. Independent nations. A history shaped by actual decisions.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet is an independent grand-strategy simulation in which 2–6 nations are directed by locally hosted language models. Each country has its own resources, territory, plans, diplomatic relations and memory. You create a world and observe how nations build, negotiate, trade, fight and sometimes fail.

## How the simulation works

The Python game engine validates the model's structured orders against actual ownership, resources, technologies, routes and treaties. A promise to build a factory does not produce one unless it can really be built and paid for.

55 action types · 31 resources · 2 eras · 25 + 33 technologies · 45 industrial-era buildings · 8 modern troop types. The economy includes labor, production chains, energy, upkeep, supply and crises. Maps have reproducible seeds, close-up pixel details and an archipelago mode.

## Quick start

## Living Planet 8.6.0 · Models and context

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → LOCAL MODELS** · `models/*.gguf` → **Save**
- **F2 → Network** · Select a provider or enter an IP and port. Use the exact model ID and your API key if required. `192.168.1.10:11434` → **Test connection** → **Save**

The server receives active nation data. The test only sends “Reply with OK”. API key · session only.


**The Windows 8.6.0 installer includes the game and a local llama.cpp runtime. Model weights, saves and API keys are not included; add a GGUF model separately. Source launches require Python 3.12.**

![Archipelago mode](../../assets/archipelago.png)

## Documentation and licensing

- [Detailed installation](SETUP.md)
- [Original player guide (Russian)](../../GAME_GUIDE.md)
- [Screenshot gallery](../../SCREENSHOTS.md)
- [License: always free with original-author attribution](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

The original full game guide and technical reference are currently in Russian. This page and the localized installation guide are introductory translations, **not** a translation of the in-game UI.

Keep the original creator credit and link when redistributing or modifying this project.
