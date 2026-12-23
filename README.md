# State of Decay 2: Ultimate Potato Config

**Author / Autor:** TechPaulo (`techpaulo200`)  
**Version / Versão:** `v1.2.0`

[![Validate INI Presets](https://github.com/techpaulo200/StateOfDecay2-Ultimate-Potato-Config/actions/workflows/validate.yml/badge.svg)](https://github.com/techpaulo200/StateOfDecay2-Ultimate-Potato-Config/actions/workflows/validate.yml)

---

## Português

> **Status do projeto:** esta atualização (`v1.2.0`) reestrutura o repositório e corrige os bugs técnicos encontrados na `v1.1.0` (seções erradas no `Engine.ini`, CVars inválidos, duplicações, travamento de VRAM em vídeo integrado e partículas invisíveis). Depois das correções de dezembro de 2026, o desenvolvimento ficará pausado até janeiro ou fevereiro de 2027.

### Sobre

Conjunto de arquivos de configuração (`.ini`) para *State of Decay 2: Juggernaut Edition* no PC, focado em reduzir o peso gráfico em computadores de entrada (referência: Intel Core i3, 4 GB de RAM, Intel UHD 620). Não é executável nem altera arquivos de instalação do jogo — apenas a pasta de configuração do usuário.

### Estrutura do repositório

```text
StateOfDecay2-Ultimate-Potato-Config/
├── presets/
│   ├── ultra-potato/       # Extremo: 640×480 @ 60%, 40 FPS cap
│   └── playable-low/       # Recomendado: 854×480 (16:9) @ 75%, 40 FPS cap
├── scripts/
│   ├── install.bat         # Instalador com backup automático (Windows)
│   └── restore.bat         # Restaura o último backup (Windows)
├── tools/
│   └── validate_configs.py # Validador automático dos arquivos .ini
├── CHANGELOG.md
└── LICENSE
```

### Qual preset escolher?

| Preset | Resolução | Escala interna | Proporção | Folhagem | Partículas (`EmitterSpawnRateScale`) | Pool de texturas | Indicado para |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`ultra-potato`** | `640×480` | `60%` (`384×288`) | 4:3 | Desativada | `0.1` (mínimo, mantém gás/fogo visíveis) | `256 MB` | Máximo alívio em PCs muito fracos |
| **`playable-low`** | `854×480` | `75%` (`640×360`) | 16:9 | Reduzida (`0.25`) | `0.5` (boa visibilidade) | `384 MB` | Melhor leitura de texto e jogabilidade |

> Use sempre os **três arquivos do mesmo preset juntos**. Não misture arquivos de presets ou versões diferentes.

### Instalação (Windows)

#### Opção 1 — Automática (recomendada)

1. Feche *State of Decay 2* completamente.
2. Baixe o repositório (ou o `.zip` em **Code → Download ZIP**) e extraia.
3. Execute `scripts\install.bat`, escolha `1` (`ultra-potato`) ou `2` (`playable-low`).
   - O script cria backup automático com data/hora em `%LOCALAPPDATA%\StateOfDecay2\Saved\Config\UltimatePotatoBackup\`.
   - Ao final, você pode escolher marcar `Engine.ini` e `Scalability.ini` como **Somente leitura** para o jogo não apagar os ajustes. O `GameUserSettings.ini` continua gravável para salvar volume e gama.
4. Para voltar ao normal depois, feche o jogo e execute `scripts\restore.bat`.

#### Opção 2 — Manual

1. Feche *State of Decay 2* completamente.
2. Pressione `Win + R`, cole o caminho abaixo e pressione Enter:
   ```text
   %LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\
   ```
   Se a pasta não existir, abra e feche o jogo uma vez para gerá-la.
3. Faça backup dos arquivos atuais `Engine.ini`, `GameUserSettings.ini` e `Scalability.ini`.
4. Copie os 3 arquivos de `presets\ultra-potato\` **ou** `presets\playable-low\` para essa pasta, substituindo os existentes.
5. *(Opcional)* Se o jogo apagar suas alterações ao abrir, clique com o botão direito em `Engine.ini` e `Scalability.ini` → **Propriedades** → marque **Somente leitura**. Não faça isso com `GameUserSettings.ini` se quiser salvar áudio e brilho pelo menu.

### O que foi corrigido na v1.2.0

- **`[ConsoleVariables]` → `[SystemSettings]` e `[/Script/Engine.RendererSettings]`** no `Engine.ini`, garantindo que a Unreal Engine 4 realmente leia os ajustes.
- Removidos `Paths=` fixos de `[Core.System]` para evitar quebra após atualizações do jogo.
- Removidos/corrigidos CVars inválidos ou inúteis (`r.Foliage.MinimumScreenSize`, `r.Foliage.LODDistanceScale`, `grass.RadiusScale`, `r.AmbientOcclusion.Enable`, `r.PostProcessingQuality`, `r.Shaders.Optimize`, `r.ScreenPercentage` duplicado).
- Adicionado `r.Streaming.LimitPoolSizeToVRAM=0` para evitar o bug de streaming limitado em iGPUs Intel (que reportam ~128 MB de VRAM dedicada).
- Adicionadas as chaves principais `ResolutionSizeX`, `ResolutionSizeY` e `FullscreenMode` no `GameUserSettings.ini`, sem sobrescrever seu volume ou gama.
- Mantida taxa mínima de partículas (`0.1` / `0.5`) para evitar gás de *bloater* e fogo invisíveis. (Se quiser desligar 100%, mude `r.EmitterSpawnRateScale=0.0` no `Scalability.ini`.)
- `r.CreateShadersOnLoad=0` por padrão para economizar RAM e tempo de carregamento em PCs com 4 GB. (Se sentir engasgos ao virar a câmera e tiver RAM sobrando, teste mudar para `1`.)

### Solução de problemas

- **O jogo ignorou a resolução/FPS:** confirme que os 3 arquivos estão na pasta certa e que não houve mistura de presets.
- **O jogo voltou as configurações ao padrão:** marque `Engine.ini` e `Scalability.ini` como **Somente leitura** (o `install.bat` faz isso se você responder `Y`).
- **Texturas borradas ou sumindo:** aumente `r.Streaming.PoolSize` no `Scalability.ini` (ex.: de `256` para `384` ou `512`).
- **Engasgos em tela de carregamento / uso alto de RAM:** mantenha `r.CreateShadersOnLoad=0` no `Engine.ini`.

### Validação técnica (para contribuidores)

```bash
python3 tools/validate_configs.py
```

O script confere sintaxe INI, seções corretas, CVars inválidos, consistência de resolução/FPS e duplicações entre `Engine.ini` e `Scalability.ini`. Ele também roda automaticamente via GitHub Actions.

### Permissão

Consulte o arquivo [LICENSE](LICENSE). Uso pessoal permitido; não redistribua nem publique cópias em outros sites sem autorização do autor (`techpaulo200`).

---

## English

> **Project status:** this update (`v1.2.0`) restructures the repository and fixes the technical bugs found in `v1.1.0` (wrong `Engine.ini` sections, invalid CVars, duplicates, iGPU VRAM pool starvation, and invisible particles). After the December 2026 fixes, development will pause until January or February 2027.

### About

Configuration files (`.ini`) for *State of Decay 2: Juggernaut Edition* on PC aimed at lowering graphics load on entry-level hardware (target reference: Intel Core i3, 4 GB RAM, Intel UHD 620). No executables or game-file patches — only user config files.

### Preset comparison

| Preset | Resolution | Internal scale | Aspect | Foliage | Particles (`EmitterSpawnRateScale`) | Texture pool | Best for |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **`ultra-potato`** | `640×480` | `60%` (`384×288`) | 4:3 | Off | `0.1` (keeps gas/fire visible) | `256 MB` | Maximum reduction on very weak PCs |
| **`playable-low`** | `854×480` | `75%` (`640×360`) | 16:9 | Low (`0.25`) | `0.5` (clear hazards) | `384 MB` | Better UI readability and gameplay |

Always copy all **three `.ini` files from the same preset**. Do not mix presets or versions.

### Installation (Windows)

- **Automatic (recommended):** close the game, extract the repo, and run `scripts\install.bat`. It creates a timestamped backup in `%LOCALAPPDATA%\StateOfDecay2\Saved\Config\UltimatePotatoBackup\` and optionally marks `Engine.ini` and `Scalability.ini` as Read-Only (keeping `GameUserSettings.ini` writable). Run `scripts\restore.bat` to revert.
- **Manual:** close the game, open `%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\` via `Win + R`, back up your existing files, and copy all 3 files from `presets\ultra-potato\` **or** `presets\playable-low\`.

### Key fixes in v1.2.0

See [CHANGELOG.md](CHANGELOG.md) for the full list. Main highlights:
- Fixed `Engine.ini` sections (`[SystemSettings]` and `[/Script/Engine.RendererSettings]`) and removed hardcoded `[Core.System]` `Paths=`.
- Removed/fixed invalid or no-op CVars (`r.Foliage.MinimumScreenSize`, `r.Foliage.LODDistanceScale`, `grass.RadiusScale`, `r.AmbientOcclusion.Enable`, `r.PostProcessingQuality`, `r.Shaders.Optimize`, duplicate `r.ScreenPercentage`).
- Fixed Intel iGPU streaming clamp with `r.Streaming.LimitPoolSizeToVRAM=0`.
- Added primary `ResolutionSizeX/Y` and `FullscreenMode` keys to `GameUserSettings.ini` without overriding user audio/gamma settings.
- Kept non-zero particle spawn rates (`0.1` / `0.5`) so bloater gas and fire hazards remain visible.
- Set `r.CreateShadersOnLoad=0` by default to reduce load time and RAM usage on 4 GB RAM systems.

### Validation

```bash
python3 tools/validate_configs.py
```

### Permission

See [LICENSE](LICENSE). Personal use allowed; do not redistribute or republish copies without permission from TechPaulo (`techpaulo200`).