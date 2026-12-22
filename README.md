# State of Decay 2: Ultimate Potato Config

**Author / Autor:** TechPaulo (`techpaulo200`)

## Português

> **Estado do projeto:** os bugs encontrados nas demais versões serão corrigidos até o final de dezembro de 2026. Depois desse período, o desenvolvimento ficará pausado até janeiro ou fevereiro de 2027. Segundo o autor, a v1.5 apresentou os resultados mais sólidos nos testes, mas os arquivos dessa versão não estão disponíveis para publicação. Este repositório contém somente os arquivos da v1.1.0. Portanto, o que está disponível para download aqui não é a v1.5 testada.

### Sobre o projeto

Este é um conjunto de arquivos de configuração (`.ini`) para *State of Decay 2: Juggernaut Edition* no PC. O objetivo é reduzir o custo gráfico e oferecer uma opção para computadores de entrada. Não é um executável nem um instalador: são configurações do jogo que você copia para a pasta de configurações do usuário.

Os arquivos publicados foram preparados para um perfil de baixa qualidade, com resolução de **640×480**, escala de resolução de **60%** e limite de **40 FPS**. Sombras, folhagem, grama e efeitos de pós-processamento também são reduzidos ou desativados. Isso pode melhorar a fluidez em alguns sistemas, mas deixa a imagem consideravelmente menos detalhada e não garante uma taxa de quadros específica.

O alvo indicado nos arquivos é hardware de entrada, como Intel Core i3, 4 GB de RAM e Intel UHD 620. Isso é uma referência do projeto, não uma garantia de compatibilidade ou desempenho para todos os PCs com essas especificações.

### Arquivos incluídos

| Arquivo | Função |
| --- | --- |
| `Engine.ini` | Define variáveis de renderização, cortes visuais e limite de FPS. |
| `GameUserSettings.ini` | Define resolução, escala de qualidade e outras opções do usuário. |
| `Scalability.ini` | Define níveis baixos de qualidade gráfica para os grupos de escalabilidade do Unreal Engine. |

Use os três arquivos da mesma versão em conjunto; não misture arquivos de versões diferentes.

### Instalação (Windows / PC)

1. Feche *State of Decay 2* completamente.
2. Pressione `Win + R`, cole o caminho abaixo e pressione Enter:
   ```text
   %LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\
   ```
   Se a pasta não existir, abra e feche o jogo uma vez para que ele gere os arquivos de configuração. O caminho pode variar conforme a edição ou instalação do jogo; use a pasta que contém os arquivos de configuração gerados pelo seu jogo.
3. Antes de substituir qualquer coisa, copie os arquivos atuais `Engine.ini`, `GameUserSettings.ini` e `Scalability.ini` para uma pasta de backup.
4. Baixe os três arquivos `.ini` deste repositório e copie-os para a pasta de configuração, substituindo os arquivos correspondentes.
5. Abra o jogo e confira se a resolução e o limite de FPS estão corretos. Alterar opções gráficas pelo menu do jogo pode fazer com que ele regrave parte das configurações.

**Não apague sua cópia de segurança.** Para voltar às configurações anteriores, feche o jogo e restaure os arquivos originais do backup. Se algo ficar incorreto, reverta antes de continuar a jogar.

### O que esperar

- A resolução de saída configurada é baixa (640×480), com escala interna de 60%; a imagem pode parecer pixelizada ou borrada.
- Folhagem, grama, sombras, partículas e efeitos visuais podem desaparecer ou ficar muito reduzidos.
- O limite configurado é 40 FPS; o jogo pode ficar abaixo disso dependendo do processador, da GPU, da memória, da temperatura e da área do mapa.
- O resultado varia entre sistemas. Faça testes curtos e compare estabilidade e fluidez com as configurações originais.
- Uma atualização do jogo ou alterações feitas no menu gráfico podem substituir configurações. Mantenha o backup para poder restaurá-las.

### Versões e testes

- **Arquivos neste repositório:** v1.1.0.
- **v1.5:** apontada pelo autor como a versão com os resultados mais sólidos nos testes, mas os arquivos não estão disponíveis para download neste repositório.
- **Correções:** bugs encontrados nas demais versões serão corrigidos até o final de dezembro de 2026; depois, o desenvolvimento ficará pausado até janeiro ou fevereiro de 2027.

### Permissão

Os arquivos são de autoria de TechPaulo (`techpaulo200`). Não redistribua nem publique cópias em outros sites sem autorização do autor.

## English

> **Project status:** bugs found in the other versions will be fixed by the end of December 2026. Development will then be paused until January or February 2027. According to the author, v1.5 produced the most solid test results, but its files are not available for publication. This repository contains only the v1.1.0 files, so the version available here is not the tested v1.5.

### About

This repository contains `.ini` configuration files for *State of Decay 2: Juggernaut Edition* on PC. The goal is to reduce graphics workload and provide an option for entry-level computers. It is not an executable or installer: the files must be copied into the game's user configuration folder.

The published files use a low-quality profile with **640×480** resolution, **60%** resolution scale, and a **40 FPS** cap. Shadows, foliage, grass, and post-processing effects are also reduced or disabled. This may improve smoothness on some systems, but it significantly reduces image quality and does not guarantee a specific frame rate.

The hardware target stated in the files is entry-level equipment such as an Intel Core i3, 4 GB RAM, and Intel UHD 620. This is a project reference, not a compatibility or performance guarantee for every PC with those specifications.

### Included files

| File | Purpose |
| --- | --- |
| `Engine.ini` | Sets rendering variables, visual reductions, and the FPS cap. |
| `GameUserSettings.ini` | Sets resolution, quality scale, and other user options. |
| `Scalability.ini` | Sets low graphics quality levels for Unreal Engine scalability groups. |

Use all three files from the same version; do not mix files from different versions.

### Installation (Windows / PC)

1. Close *State of Decay 2* completely.
2. Press `Win + R`, paste the path below, and press Enter:
   ```text
   %LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\
   ```
   If the folder does not exist, launch and close the game once so it can generate its configuration files. The path may vary by game edition or installation; use the folder containing the configuration files generated by your game.
3. Before replacing anything, back up the existing `Engine.ini`, `GameUserSettings.ini`, and `Scalability.ini` files.
4. Download the three `.ini` files from this repository and copy them into the configuration folder, replacing the matching files.
5. Launch the game and check the resolution and FPS cap. Changing graphics options in-game may cause it to rewrite some settings.

**Keep your backup.** To restore your previous settings, close the game and replace the files with your backups. If anything looks or behaves incorrectly, restore the originals before continuing to play.

### What to expect

- The configured output resolution is low (640×480), with 60% internal resolution scale; the image may look pixelated or blurry.
- Foliage, grass, shadows, particles, and visual effects may be removed or substantially reduced.
- The configured cap is 40 FPS; actual performance can be lower depending on CPU, GPU, memory, temperature, and the area being played.
- Results vary by system. Run short tests and compare stability and smoothness against the original settings.
- Game updates or changes made in the graphics menu may replace settings. Keep the backup so you can restore them.

### Versions and testing

- **Files in this repository:** v1.1.0.
- **v1.5:** identified by the author as the version with the most solid test results, but its files are not available to download from this repository.
- **Bug fixes:** bugs found in the other versions will be fixed by the end of December 2026; development will then be paused until January or February 2027.

### Permission

These files were created by TechPaulo (`techpaulo200`). Do not redistribute or republish copies on other sites without the author's permission.

## Atualização final / Final update

**Português:** As demais versões apresentaram bugs, que serão corrigidos até o final de dezembro de 2026. Depois disso, o desenvolvimento ficará pausado até janeiro ou fevereiro de 2027.

**English:** The other versions had bugs that will be fixed by the end of December 2026. Development will then be paused until January or February 2027.