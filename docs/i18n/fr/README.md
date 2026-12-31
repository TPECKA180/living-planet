Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — des civilisations autonomes pilotées par l’IA

**Modèles de langage locaux. États indépendants. Une histoire façonnée par des décisions réelles.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet est un simulateur de grande stratégie dans lequel 2 à 6 États sont dirigés par des modèles de langage exécutés localement. Chaque pays possède ses ressources, son territoire, ses plans, sa diplomatie et sa mémoire. Créez un monde et observez comment les nations construisent, négocient, commercent, se battent et subissent les conséquences.

## Fonctionnement de la simulation

Le moteur Python vérifie les ordres structurés de l’IA selon la propriété des territoires, les ressources, les technologies, les itinéraires et les traités. Déclarer « je construis une usine » ne crée pas d’usine sans conditions ni financement réels.

55 types d’actions · 31 ressources · 2 ères · 25 + 33 technologies · 45 bâtiments industriels · 8 types de troupes modernes. L’économie comprend main-d’œuvre, chaînes de production, énergie, entretien, ravitaillement et crises. Les cartes sont reproductibles grâce à une graine et un mode archipel est proposé.

## Démarrage rapide

## Living Planet 8.6.0 · Modèles et contexte

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODÈLES LOCAUX** · `models/*.gguf` → **Enregistrer**
- **F2 → Réseau** · Choisissez un fournisseur ou saisissez l’adresse IP et le port, puis l’ID du modèle et la clé si nécessaire. `192.168.1.10:11434` → **Tester la connexion** → **Enregistrer**

Le serveur reçoit les données du pays actif. Le test envoie seulement « Reply with OK ». Clé API · session actuelle.


**L’installateur Windows 8.6.0 inclut le jeu et le moteur local llama.cpp. Les poids, sauvegardes et clés API ne sont pas fournis ; ajoutez séparément un modèle GGUF. Python 3.12 est requis pour lancer les sources.**

![Archipelago mode](../../assets/archipelago.png)

## Documentation et licence

- [Installation détaillée](SETUP.md)
- [Guide complet (russe)](../../GAME_GUIDE.md)
- [Galerie de captures](../../SCREENSHOTS.md)
- [Licence : gratuité permanente et attribution obligatoire](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

Le manuel complet et la documentation technique d’origine sont pour l’instant en russe. Cette page et le guide d’installation traduit sont des introductions localisées, **pas une traduction de l’interface du jeu**.

Toute redistribution ou modification doit conserver le crédit du créateur initial et le lien vers le dépôt d’origine.
