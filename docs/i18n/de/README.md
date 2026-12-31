Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — autonome KI-Zivilisationen

**Lokale Sprachmodelle. Unabhängige Staaten. Eine Geschichte aus echten Entscheidungen.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet ist eine Strategiesimulation, in der 2–6 Staaten von lokal ausgeführten Sprachmodellen gesteuert werden. Jedes Land besitzt eigene Ressourcen, Gebiete, Pläne, diplomatische Beziehungen und ein Gedächtnis. Erstelle eine Welt und beobachte, wie Staaten bauen, verhandeln, handeln, Krieg führen und mit Folgen umgehen.

## So funktioniert die Simulation

Die Python-Spielengine prüft strukturierte KI-Befehle anhand von Besitzverhältnissen, Ressourcen, Technologien, Routen und Verträgen. Die Aussage „Ich baue eine Fabrik“ erschafft keine Fabrik, wenn Voraussetzungen oder Mittel fehlen.

55 Aktionstypen · 31 Ressourcen · 2 Epochen · 25 + 33 Technologien · 45 Industriegebäude · 8 moderne Truppentypen. Die Wirtschaft umfasst Arbeitskräfte, Produktionsketten, Energie, Unterhalt, Versorgung und Krisen. Karten sind über Seeds reproduzierbar; es gibt einen Archipel-Modus.

## Schnellstart

## Living Planet 8.6.0 · Modelle und Kontext

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → LOKALE MODELLE** · `models/*.gguf` → **Speichern**
- **F2 → Netzwerk** · Anbieter wählen oder IP und Port eingeben. Modell-ID und bei Bedarf API-Schlüssel eintragen. `192.168.1.10:11434` → **Verbindung prüfen** → **Speichern**

Der Server erhält Daten des aktiven Landes. Der Test sendet nur „Reply with OK“. API-Schlüssel · nur diese Sitzung.


**Der Windows-Installer 8.6.0 enthält das Spiel und eine lokale llama.cpp-Laufzeit. Modellgewichte, Spielstände und API-Schlüssel sind nicht enthalten; eine GGUF-Modell-Datei muss separat hinzugefügt werden. Für den Start aus dem Quellcode ist Python 3.12 erforderlich.**

![Archipelago mode](../../assets/archipelago.png)

## Dokumentation und Lizenz

- [Installationsanleitung](SETUP.md)
- [Vollständiges Handbuch (Russisch)](../../GAME_GUIDE.md)
- [Screenshot-Galerie](../../SCREENSHOTS.md)
- [Lizenz: dauerhaft kostenlos und mit Urheberangabe](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

Das vollständige Handbuch und die technische Referenz liegen derzeit auf Russisch vor. Diese Seite und die übersetzte Installationsanleitung sind lokalisierte Einführungen, **keine Übersetzung der Spieloberfläche**.

Bei Weitergabe oder Änderungen müssen ursprünglicher Autor und Repository-Link erhalten bleiben.
