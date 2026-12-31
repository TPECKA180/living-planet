Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# Installazione e primo avvio

[Panoramica tradotta](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · Modelli e contesto

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODELLI LOCALI** · `models/*.gguf` → **Salva**
- **F2 → Rete** · Scegli un fornitore o inserisci IP e porta, ID del modello e chiave se richiesta. `192.168.1.10:11434` → **Prova connessione** → **Salva**

Il server riceve i dati del paese attivo. Il test invia solo «Reply with OK». Chiave API · sessione corrente.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
