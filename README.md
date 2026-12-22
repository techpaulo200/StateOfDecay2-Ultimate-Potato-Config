# State of Decay 2: Ultimate Potato Config

Autor / Author: TechPaulo (`techpaulo200`)

## Português

> **Estado do projeto:** desenvolvimento pausado temporariamente até janeiro ou fevereiro de 2027. A versão v1.5 foi a que apresentou os resultados mais sólidos nos testes do autor, mas os ficheiros dessa versão não estão disponíveis para publicação. Este repositório contém apenas os ficheiros da v1.1.0; não confundas a versão testada com a versão que podes descarregar aqui.

Esta configuração procura tornar o jogo mais jogável em PCs de entrada, reduzindo resolução e qualidade visual. Os ficheiros publicados definem 640×480 e limite de 40 FPS. Os resultados variam conforme o hardware e não há garantia de uma taxa de quadros específica.

### Instalação (Windows / PC)

1. Fecha State of Decay 2.
2. Pressiona `Win + R` e abre `%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\`. Se a pasta não existir, inicia e fecha o jogo uma vez; o caminho pode variar conforme a edição/instalação.
3. Faz uma cópia de segurança dos ficheiros `Engine.ini`, `GameUserSettings.ini` e `Scalability.ini` que já estiverem nessa pasta.
4. Copia para essa pasta os três ficheiros `.ini` deste repositório, substituindo os existentes.
5. Inicia o jogo e confirma se a resolução e o limite de FPS estão como esperado. Alterar opções gráficas no menu pode fazer o jogo regravar os ficheiros.

Para reverter, fecha o jogo e repõe os ficheiros da cópia de segurança. A configuração reduz bastante detalhes, sombras, folhagem e efeitos; a imagem pode ficar muito pixelizada.

### Ficheiros

- `Engine.ini` — variáveis de renderização e limite de FPS.
- `GameUserSettings.ini` — resolução, limite de FPS e níveis de qualidade.
- `Scalability.ini` — níveis de qualidade gráfica.

Não redistribuas os ficheiros sem autorização do autor.

## English

> **Project status:** development is temporarily paused until January or February 2027. Version v1.5 produced the author's most solid test results, but its files are not available for publication. This repository contains only the v1.1.0 files; the tested version and the version downloadable here are not the same.

This configuration aims to make the game more playable on entry-level PCs by reducing resolution and visual quality. The published files set 640×480 resolution and a 40 FPS cap. Results vary by hardware; no specific frame rate is guaranteed.

### Installation (Windows / PC)

1. Close State of Decay 2.
2. Press `Win + R` and open `%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\`. If the folder does not exist, launch and close the game once; the path may vary by edition/installation.
3. Back up any existing `Engine.ini`, `GameUserSettings.ini`, and `Scalability.ini` files in that folder.
4. Copy the three `.ini` files from this repository into that folder, replacing the existing files.
5. Launch the game and check the resolution and FPS cap. Changing graphics options in-game may cause it to rewrite the files.

To revert, close the game and restore your backups. This configuration significantly reduces detail, shadows, foliage, and effects, so the image may look very pixelated.

### Files

- `Engine.ini` — rendering variables and FPS cap.
- `GameUserSettings.ini` — resolution, FPS cap, and quality levels.
- `Scalability.ini` — graphics quality levels.

Do not redistribute the files without the author's permission.