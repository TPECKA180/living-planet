Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — AI가 운영하는 자율 문명

**로컬 언어 모델. 독립 국가. 실제 결정으로 만들어지는 역사.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet은 로컬에서 실행되는 언어 모델이 2~6개 국가의 결정을 내리는 대전략 시뮬레이션입니다. 각 국가는 고유한 자원, 영토, 계획, 외교 관계, 기억을 가집니다. 세계를 만들고 국가가 건설하고 협상하며 교역하고 전쟁을 벌인 뒤 그 결과를 감당하는 모습을 관찰할 수 있습니다.

## 시뮬레이션의 작동 방식

Python 게임 엔진은 AI가 출력한 구조화 명령을 영토 소유권, 자원, 기술, 경로, 조약에 비추어 검사합니다. AI가 '공장을 짓겠다'고 말해도 실제 건설 조건과 비용을 충족하지 않으면 공장은 생기지 않습니다.

55종의 행동 · 31종의 자원 · 2개 시대 · 25 + 33개 기술 · 산업 시대 건물 45종 · 현대 군대 유형 8종. 경제는 노동력, 생산망, 에너지, 유지비, 보급, 위기를 다룹니다. 시드로 재현 가능한 지도와 군도 모드가 있습니다.

## 빠른 시작

## Living Planet 8.6.0 · 모델 및 컨텍스트

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → 로컬 모델** · `models/*.gguf` → **저장**
- **F2 → 네트워크** · 제공업체를 선택하거나 IP와 포트, 모델 ID, 필요한 키를 입력하세요. `192.168.1.10:11434` → **연결 테스트** → **저장**

서버에 현재 국가의 데이터를 보냅니다. 테스트는 “Reply with OK”만 보냅니다. API 키 · 현재 세션만.


**Windows용 8.6.0 설치 프로그램에는 게임과 로컬 llama.cpp 런타임이 포함됩니다. 모델 가중치, 저장 파일, API 키는 포함되지 않으므로 GGUF 모델을 별도로 추가하세요. 소스 코드 실행에는 Python 3.12가 필요합니다.**

![Archipelago mode](../../assets/archipelago.png)

## 문서 및 라이선스

- [설치 및 첫 실행](SETUP.md)
- [전체 게임 가이드(러시아어)](../../GAME_GUIDE.md)
- [스크린샷 갤러리](../../SCREENSHOTS.md)
- [라이선스: 무료 배포 및 원저작자 표시 의무](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

전체 게임 가이드와 기술 문서 원본은 현재 러시아어입니다. 이 페이지와 번역된 설치 안내는 입문용 번역이며 **게임 내 UI가 한국어로 번역되었다는 뜻은 아닙니다**.

프로젝트를 재배포하거나 수정할 때 원저작자와 원본 저장소 링크를 반드시 유지해야 합니다.
