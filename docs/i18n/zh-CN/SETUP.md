Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 安装与首次运行

[本地化项目介绍](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · 模型与上下文

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → 本地模型** · `models/*.gguf` → **保存**
- **F2 → 网络** · 选择服务商或输入 IP 与端口，填写模型 ID 和所需的密钥。 `192.168.1.10:11434` → **测试连接** → **保存**

服务器会收到当前国家的数据。测试仅发送“Reply with OK”。 API 密钥 · 仅本次会话.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
