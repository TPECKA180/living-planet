Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# インストールと初回起動

[翻訳版プロジェクト概要](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · モデルとコンテキスト

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → ローカルモデル** · `models/*.gguf` → **保存**
- **F2 → ネットワーク** · プロバイダーを選ぶか IP とポートを入力し、モデル ID と必要なキーを指定します。 `192.168.1.10:11434` → **接続テスト** → **保存**

サーバーに現在の国のデータを送信します。テストでは「Reply with OK」のみ送信します。 API キー · 今回のみ.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
