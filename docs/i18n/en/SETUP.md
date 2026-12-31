Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# Installation and first launch

[Localized project overview](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · Models and context

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → LOCAL MODELS** · `models/*.gguf` → **Save**
- **F2 → Network** · Select a provider or enter an IP and port. Use the exact model ID and your API key if required. `192.168.1.10:11434` → **Test connection** → **Save**

The server receives active nation data. The test only sends “Reply with OK”. API key · session only.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
