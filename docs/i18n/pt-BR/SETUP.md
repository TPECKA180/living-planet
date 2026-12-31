Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# Instalação e primeiro uso

[Visão geral traduzida](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · Modelos e contexto

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODELOS LOCAIS** · `models/*.gguf` → **Salvar**
- **F2 → Rede** · Escolha um provedor ou informe IP e porta, ID do modelo e chave se necessário. `192.168.1.10:11434` → **Testar conexão** → **Salvar**

O servidor recebe dados do país ativo. O teste envia só “Reply with OK”. Chave API · sessão atual.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
