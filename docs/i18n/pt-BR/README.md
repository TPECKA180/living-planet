Original Living Planet («Живая планета») was created by TPECKA180; original source: https://github.com/TPECKA180/living-planet.

# 🌍 Living Planet — civilizações autônomas com IA

**Modelos de linguagem locais. Países independentes. História construída por decisões reais.**

**Languages / Языки:** [English](../en/README.md) · [Русский](../../../README.md) · [Español](../es/README.md) · [简体中文](../zh-CN/README.md) · [Português (Brasil)](../pt-BR/README.md) · [Deutsch](../de/README.md) · [Français](../fr/README.md) · [日本語](../ja/README.md) · [한국어](../ko/README.md) · [Italiano](../it/README.md)

![Living Planet interface](../../assets/interface.png)

Living Planet é um simulador de grande estratégia no qual 2 a 6 países são governados por modelos de linguagem executados localmente. Cada país possui recursos, território, planos, diplomacia e memória próprios. Crie um mundo e acompanhe como eles constroem, negociam, comercializam, entram em guerra e enfrentam consequências.

## Como funciona a simulação

O motor em Python valida as ordens estruturadas das IAs de acordo com território, recursos, tecnologias, rotas e tratados. Dizer “vou construir uma fábrica” não cria uma fábrica sem condições e recursos reais.

55 tipos de ações · 31 recursos · 2 eras · 25 + 33 tecnologias · 45 edifícios da era industrial · 8 tipos de tropas modernas. A economia inclui trabalhadores, cadeias produtivas, energia, manutenção, suprimentos e crises. Há mapas reproduzíveis por seed e um modo arquipélago.

## Início rápido

## Living Planet 8.6.0 · Modelos e contexto

[SETUPGAME.exe](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/SETUPGAME.exe) · [ZIP](https://github.com/TPECKA180/living-planet/releases/download/v8.6.0/LivingPlanet-8.6.0-Portable.zip)

- **F2 → MODELOS LOCAIS** · `models/*.gguf` → **Salvar**
- **F2 → Rede** · Escolha um provedor ou informe IP e porta, ID do modelo e chave se necessário. `192.168.1.10:11434` → **Testar conexão** → **Salvar**

O servidor recebe dados do país ativo. O teste envia só “Reply with OK”. Chave API · sessão atual.


**O instalador para Windows 8.6.0 inclui o jogo e o runtime local llama.cpp. Pesos, saves e chaves de API não estão incluídos; adicione um modelo GGUF separadamente. A execução pelo código-fonte requer Python 3.12.**

![Archipelago mode](../../assets/archipelago.png)

## Documentação e licença

- [Instalação detalhada](SETUP.md)
- [Guia completo (russo)](../../GAME_GUIDE.md)
- [Galeria de imagens](../../SCREENSHOTS.md)
- [Licença: distribuição gratuita e crédito obrigatório](../../../LICENSE) · [Русский перевод лицензии](../../../LICENSE.ru.md)
- [GitHub / Source](https://github.com/TPECKA180/living-planet)

O guia completo do jogo e as referências técnicas originais ainda estão em russo. Esta página e o guia de instalação traduzido são introduções localizadas, **não** uma tradução da interface do jogo.

Ao redistribuir ou modificar o projeto, mantenha os créditos do criador original e o link do repositório.
