Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 설치 및 첫 실행

[번역된 프로젝트 개요](README.md) · [GitHub](https://github.com/TPECKA180/living-planet) · [Original setup guide (Russian)](../../SETUP.md)

## Living Planet 8.6.0 · 모델 및 컨텍스트

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → 로컬 모델** · `models/*.gguf` → **저장**
- **F2 → 네트워크** · 제공업체를 선택하거나 IP와 포트, 모델 ID, 필요한 키를 입력하세요. `192.168.1.10:11434` → **연결 테스트** → **저장**

서버에 현재 국가의 데이터를 보냅니다. 테스트는 “Reply with OK”만 보냅니다. API 키 · 현재 세션만.

## Python 3.12

`python -m pip install -r requirements.txt` → `python main.py`
