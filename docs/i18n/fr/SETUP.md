Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# Installation et premier lancement

[Présentation traduite](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · Modèles et contexte

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODÈLES LOCAUX** · `models/*.gguf` → **Enregistrer**
- **F2 → Réseau** · Choisissez un fournisseur ou saisissez l’adresse IP et le port, puis l’ID du modèle et la clé si nécessaire. `192.168.1.10:11434` → **Tester la connexion** → **Enregistrer**

Le serveur reçoit les données du pays actif. Le test envoie seulement « Reply with OK ». Clé API · session actuelle.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
