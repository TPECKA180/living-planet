Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — civiltà autonome guidate dall'IA

**Modelli linguistici locali. Stati indipendenti. Una storia nata da decisioni reali.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet è un simulatore strategico in cui 2–6 stati vengono gestiti da modelli linguistici eseguiti in locale. Ogni paese ha risorse, territori, piani, relazioni diplomatiche e memoria propri. Crea un mondo e osserva come gli stati costruiscono, negoziano, commerciano, combattono e affrontano le conseguenze.

## Come funziona la simulazione

Il motore Python verifica gli ordini strutturati dell'IA in base a proprietà, risorse, tecnologie, percorsi e trattati. Dire «costruisco una fabbrica» non crea una fabbrica se mancano risorse o requisiti reali.

55 tipi di azione · 31 risorse · 2 epoche · 25 + 33 tecnologie · 45 edifici industriali · 8 tipi di truppe moderne. L'economia comprende lavoratori, filiere produttive, energia, manutenzione, rifornimenti e crisi. Le mappe sono riproducibili tramite seed ed è disponibile una modalità arcipelago.

## Avvio rapido

## Living Planet 8.6.0 · Modelli e contesto

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODELLI LOCALI** · `models/*.gguf` → **Salva**
- **F2 → Rete** · Scegli un fornitore o inserisci IP e porta, ID del modello e chiave se richiesta. `192.168.1.10:11434` → **Prova connessione** → **Salva**

Il server riceve i dati del paese attivo. Il test invia solo «Reply with OK». Chiave API · sessione corrente.


**Il programma di installazione Windows 8.6.0 include il gioco e il runtime locale llama.cpp. Pesi, salvataggi e chiavi API non sono inclusi; aggiungi un modello GGUF separatamente. Per avviare il codice sorgente serve Python 3.12.**

![Archipelago mode](../../assets/archipelago.png)

## Documentazione e licenza

- [Installazione dettagliata](SETUP.md)
- [Guida completa (russo)](../../GAME_GUIDE.md)
- [Galleria immagini](../../SCREENSHOTS.md)
- [Licenza: distribuzione gratuita e attribuzione obbligatoria](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

La guida completa e la documentazione tecnica originale sono attualmente in russo. Questa pagina e la guida di installazione tradotta sono introduzioni localizzate, **non** una traduzione dell'interfaccia di gioco.

Quando ridistribuisci o modifichi il progetto, mantieni il credito all'autore originale e il collegamento al repository.
