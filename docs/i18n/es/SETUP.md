Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# Instalación y primer inicio

[Presentación traducida](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · Modelos y contexto

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODELOS LOCALES** · `models/*.gguf` → **Guardar**
- **F2 → Red** · Elige un proveedor o escribe la IP y el puerto, el ID del modelo y la clave si hace falta. `192.168.1.10:11434` → **Probar conexión** → **Guardar**

El servidor recibe datos del país activo. La prueba envía solo «Reply with OK». Clave API · sesión actual.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
