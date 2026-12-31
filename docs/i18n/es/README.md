Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — civilizaciones autónomas con IA

**Modelos de lenguaje locales. Países independientes. Una historia formada por decisiones reales.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet es un simulador de gran estrategia en el que entre 2 y 6 países toman decisiones mediante modelos de lenguaje ejecutados localmente. Cada país tiene recursos, territorio, planes, relaciones diplomáticas y memoria propios. Crea un mundo y observa cómo construyen, negocian, comercian, luchan y afrontan las consecuencias.

## Cómo funciona la simulación

El motor de Python comprueba las órdenes estructuradas de la IA según el territorio, los recursos, las tecnologías, las rutas y los tratados. Decir «construyo una fábrica» no crea una fábrica si no puede construirse y pagarse.

55 tipos de acciones · 31 recursos · 2 eras · 25 + 33 tecnologías · 45 edificios de la era industrial · 8 tipos de tropas modernas. La economía incluye trabajadores, cadenas de producción, energía, mantenimiento, suministros y crisis. Los mapas se generan mediante una semilla reproducible y existe un modo archipiélago.

## Inicio rápido

## Living Planet 8.6.0 · Modelos y contexto

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODELOS LOCALES** · `models/*.gguf` → **Guardar**
- **F2 → Red** · Elige un proveedor o escribe la IP y el puerto, el ID del modelo y la clave si hace falta. `192.168.1.10:11434` → **Probar conexión** → **Guardar**

El servidor recibe datos del país activo. La prueba envía solo «Reply with OK». Clave API · sesión actual.


**El instalador de Windows 8.6.0 incluye el juego y el motor local llama.cpp. No incluye pesos, partidas guardadas ni claves API; añade un modelo GGUF por separado. Para ejecutar el código fuente se necesita Python 3.12.**

![Archipelago mode](../../assets/archipelago.png)

## Documentación y licencia

- [Guía de instalación](SETUP.md)
- [Manual completo (en ruso)](../../GAME_GUIDE.md)
- [Galería de capturas](../../SCREENSHOTS.md)
- [Licencia: distribución gratuita y atribución obligatoria](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

El manual completo y la documentación técnica original están en ruso. Esta página y la guía de instalación localizada son traducciones introductorias, **no** una traducción de la interfaz del juego.

Al distribuir o modificar este proyecto, conserva el nombre del creador original y el enlace al repositorio.
