Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — AIが動かす自律文明

**ローカル言語モデル。独立した国家。実際の意思決定が紡ぐ歴史。**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet は、ローカルで動く言語モデルが 2〜6 か国の意思決定を行うグランドストラテジー・シミュレーションです。各国には独自の資源、領土、計画、外交関係、記憶があります。世界を作成し、国家が建設・交渉・貿易・戦争を行い、その結果を受け止める様子を観察できます。

## シミュレーションの仕組み

Python製のゲームエンジンは、AIが出力した構造化命令を領土の所有権、資源、技術、経路、条約に照らして検証します。「工場を建てる」と宣言するだけでは、条件と費用が満たされない限り工場は建ちません。

55種類の行動 · 31種類の資源 · 2つの時代 · 25 + 33種類の技術 · 工業時代の建物45種類 · 近代兵種8種類。経済には労働力、生産工程、エネルギー、維持費、補給、危機が含まれます。シードで再現できるマップと群島モードがあります。

## クイックスタート

## Living Planet 8.6.0 · モデルとコンテキスト

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → ローカルモデル** · `models/*.gguf` → **保存**
- **F2 → ネットワーク** · プロバイダーを選ぶか IP とポートを入力し、モデル ID と必要なキーを指定します。 `192.168.1.10:11434` → **接続テスト** → **保存**

サーバーに現在の国のデータを送信します。テストでは「Reply with OK」のみ送信します。 API キー · 今回のみ.


**Windows 版 8.6.0 のインストーラーにはゲームとローカル llama.cpp ランタイムが含まれます。モデルの重み、セーブデータ、API キーは含まれないため、GGUF モデルを別途追加してください。ソースからの起動には Python 3.12 が必要です。**

![Archipelago mode](../../assets/archipelago.png)

## ドキュメントとライセンス

- [セットアップ手順](SETUP.md)
- [完全版ガイド（ロシア語）](../../GAME_GUIDE.md)
- [スクリーンショット](../../SCREENSHOTS.md)
- [ライセンス：無料配布と原作者表記が必須](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

完全なゲームガイドと技術資料は現在ロシア語です。本ページと翻訳版セットアップガイドは入門用の翻訳であり、**ゲーム内UIの日本語化を意味しません**。

再配布や改変を行う場合、原作者の表示と元のリポジトリへのリンクを必ず残してください。
