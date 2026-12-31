Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# Installation und erster Start

[Lokalisierte Projektübersicht](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · Modelle und Kontext

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → LOKALE MODELLE** · `models/*.gguf` → **Speichern**
- **F2 → Netzwerk** · Anbieter wählen oder IP und Port eingeben. Modell-ID und bei Bedarf API-Schlüssel eintragen. `192.168.1.10:11434` → **Verbindung prüfen** → **Speichern**

Der Server erhält Daten des aktiven Landes. Der Test sendet nur „Reply with OK“. API-Schlüssel · nur diese Sitzung.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
