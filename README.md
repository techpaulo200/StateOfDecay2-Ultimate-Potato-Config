================================================================================
STATE OF DECAY 2: ULTIMATE POTATO CONFIG (v1.1.0 - v1.5)
Author / Autor: TechPaulo (techpaulo200)
Target / Alvo: Entry-Level PCs (Intel Core i3 / Celeron, 4GB RAM, Intel UHD 620)
Repository / Repositorio: https://github.com/techpaulo200/StateOfDecay2-Ultimate-Potato-Config
Rights / Direitos: All Rights Reserved - No Re-uploading Without Permission
​[ ENGLISH ]
​1. OVERVIEW
​Ultimate Potato Config is a collection of custom Unreal Engine 4 configuration
presets (Engine.ini, GameUserSettings.ini, Scalability.ini) built to maximize
stability and playability in State of Decay 2: Juggernaut Edition on ultra-low-end
PCs and laptops with integrated graphics and 4GB of RAM.
​Current Testing Status:
​v1.1.0 (Tested - Approved Release / Update from 0.2.0-alpha): 640x480 @ 40 FPS,
balanced cuts. Validated as the stable baseline so far.
​v1.2 Beta (Testing Soon - Extreme Potato Test): 512x384 @ 35 FPS,
aggressive foliage/grass culling and visual cuts.
​v1.3 (Testing Soon - VRAM Focus): Cuts shared video memory usage
(~192 MB texture pool) and lowers heavy rendering overhead.
​v1.4 (Failed Testing - Too Many Stutters): System RAM & CPU changes
caused heavy stutters in action/city tests; rejected in its current form.
​v1.5 (Failed Testing - Too Many Stutters): Frame-pacing, audio, and
dual-preset build experienced noticeable stutters/lag spikes; rejected in
its current form.
​2. INSTALLATION GUIDE
​1) Close State of Decay 2 completely.
​2) Press Win + R, paste the path below, and press Enter:
%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\
​3) Make a backup copy of your original Engine.ini, GameUserSettings.ini, and
Scalability.ini files.
​4) Open the folder of the version you want to use and copy the three .ini files
into WindowsNoEditor, replacing existing files.
​5) Right-click GameUserSettings.ini -> Properties -> check "Read-only" -> Apply.
(This prevents the game from resetting custom resolution and FPS limits).
​6) Launch the game and avoid changing video settings inside the in-game menu.
​3. MONITORING VRAM & PERFORMANCE
​Use MSI Afterburner / RivaTuner or Intel Graphics Command Center overlay to
monitor exact GPU VRAM, system RAM usage, and frame pacing in real time.
​Engine statistics commands (stat streaming, stat gpu, stat memory, stat fps)
are also included in Engine.ini for builds with console access enabled.
​4. COMPLETE CHANGELOG (ENGLISH)
​[v1.5 - Final Polish & Dual-Preset Release] (Tested - Rejected / Stuttering)
​Tuned thread synchronization (r.OneFrameThreadLag=0) for lower input latency
and smoother frame pacing.
​Limited audio channels (AudioMaxChannels=16) to save CPU cycles during large
zombie hordes.
​Packaged two ready-to-use profiles:
01_Standard_640x480_40FPS (Balanced potato profile, 192 MB VRAM pool)
02_Extreme_Emergency_512x384_35FPS (Ultra-low-end mode, 160 MB VRAM pool)
​Test result: Rejected due to stutters/freezes during gameplay.
​[v1.4 - System RAM & CPU Optimization] (Tested - Rejected / Stuttering)
​Enabled asynchronous level loading threads (s.AsyncLoadingThreadEnabled=1)
and capped streaming update time limits (2.0 ms) to stop driving stutters.
​Enabled animation Update Rate Optimization (a.URO.ForceInterpolation=1) and
disabled cloth physics (p.ClothPhysics=0) to relieve dual-core CPUs.
​Set faster Unreal Engine Garbage Collection (gc.TimeBetweenPurgingPendingKillObjects=15)
to keep 4GB RAM systems from filling up over long sessions.
​Pushed skeletal mesh LOD bias to 4 (r.SkeletalMeshLODBias=4).
​Test result: Rejected due to excessive stutters in demanding areas.
​[v1.3 - Maximum VRAM Reduction] (Scheduled for testing)
​Lowered fixed texture streaming pool from 250 MB to 192 MB
(r.Streaming.PoolSize=192, r.Streaming.UseFixedPoolSize=1).
​Enabled aggressive mip dropping (r.Streaming.DropMips=1, r.Streaming.MipBias=3.5)
and capped effective texture screen size to 480p (r.Streaming.MaxEffectiveScreenSize=480).
​Reduced hidden primitive texture scale (r.Streaming.HiddenPrimitiveScale=0.5),
switched to lighter 32-bit scene color format (r.SceneColorFormat=3), and
disabled environment reflections (r.ReflectionEnvironment=0).
​Reduced shadow map resolution to 16 (r.Shadow.MaxResolution=16).
​[v1.2 Beta - Extreme Potato Edition] (Scheduled for testing)
​Lowered resolution to 512x384 (4:3) with 60% internal render scaling.
​Locked frame rate cap at 35 FPS (t.MaxFPS=35 / FrameRateLimit=35) for steady
frame pacing on entry-level dual-core CPUs.
​Enabled maximum foliage and grass culling (foliage.Enable=0, foliage.CullAll=1,
foliage.DiscardDataOnLoad=1, foliage.MinimumScreenSize=100.0).
​Disabled decals, environment reflections, sky lighting, capsule shadows,
subsurface scattering, and color grading.
​Refactored Engine.ini and Scalability.ini to remove duplicate parameters.
​[v1.1.0 - Stable Release (Update from 0.2.0-alpha)] (Tested - Approved Base)
​First full release succeeding 0.2.0-alpha, targeting Core i3, 4GB RAM, and Intel UHD 620.
​Fixed 640x480 resolution (60% internal scale) and 40 FPS frame lock.
​Removed grass, foliage density, dynamic shadows, and post-processing.
​5. PERMISSIONS & LICENSE
​Copyright (c) techpaulo200. All Rights Reserved.
​No re-uploading, mirroring, or redistribution on external sites/Discord/mod portals.
​No unauthorized modifications or bundling into modpacks without permission.
​No monetization or paywalled links.
​Showcase videos and benchmarks are allowed with credit to techpaulo200 and a
link to: https://github.com/techpaulo200/StateOfDecay2-Ultimate-Potato-Config
​6. AUTHOR NOTE (ENGLISH)
​I built this project from hands-on testing on modest hardware because I know how
frustrating it is when a great survival game stutters or drops frames right when
things get intense. Every version here comes from trial, error, and tuning until
it feels genuinely playable on limited PCs.
​================================================================================
[ PORTUGUES ]
​1. VISAO GERAL
​O Ultimate Potato Config e uma colecao de perfis personalizados da Unreal Engine 4
(Engine.ini, GameUserSettings.ini, Scalability.ini) criados para resgatar a
jogabilidade e garantir estabilidade no State of Decay 2: Juggernaut Edition em
PCs e notebooks ultra fracos com video integrado e 4GB de RAM.
​Status Atual dos Testes:
​v1.1.0 (Testada - Versao Aprovada / Atualizacao da 0.2.0-alpha): 640x480 @ 40 FPS,
cortes equilibrados. Validada como a base estavel ate o momento.
​v1.2 Beta (Em Breve - Teste Ultra Extremo): 512x384 @ 35 FPS, corte
agressivo de folhagem/grama e reducoes visuais.
​v1.3 (Em Breve - Foco em VRAM): Reduz o consumo de memoria de video
compartilhada (~192 MB) e alivia custos de renderizacao.
​v1.4 (Reprovada nos Testes - Travando Demais): Ajustes de RAM e CPU
apresentaram travamentos excessivos; descartada no estado atual.
​v1.5 (Reprovada nos Testes - Travando Demais): Ajustes de frame-time,
audio e presets apresentaram engasgos/travadas; descartada no estado atual.
​2. GUIA DE INSTALACAO
​1) Feche o State of Decay 2 completamente.
​2) Pressione Win + R, cole o caminho abaixo e aperte Enter:
%LOCALAPPDATA%\StateOfDecay2\Saved\Config\WindowsNoEditor\
​3) Faca uma copia de backup dos seus arquivos originais Engine.ini,
GameUserSettings.ini e Scalability.ini.
​4) Abra a pasta da versao que deseja usar e copie os tres arquivos .ini para
dentro de WindowsNoEditor, substituindo os existentes.
​5) Clique com o botao direito em GameUserSettings.ini -> Propriedades -> marque
"Somente leitura" -> clique em Aplicar e OK.
(Isso impede que o jogo resete a resolucao customizada e o limite de FPS).
​6) Abra o jogo e evite mexer nas opcoes graficas dentro do menu interno.
​3. MONITORAMENTO DE VRAM E DESEMPENHO
​Use o MSI Afterburner / RivaTuner ou o painel da Intel Graphics para ver o
consumo exato de VRAM da GPU, RAM do sistema e estabilidade de quadros em
tempo real na tela.
​Comandos internos da engine (stat streaming, stat gpu, stat memory, stat fps)
tambem foram incluidos no Engine.ini para builds com console habilitado.
​4. CHANGELOG COMPLETO (PORTUGUES)
​[v1.5 - Polimento Final e Pacote Duplo] (Testada - Reprovada / Travando Demais)
​Ajuste na sincronizacao de thread (r.OneFrameThreadLag=0) para menor atraso
de resposta (input lag) e frame-time mais estavel.
​Limite de canais de audio (AudioMaxChannels=16) para economizar CPU em
hordas grandes de zumbis.
​Inclusao de dois perfis prontos para uso:
01_Standard_640x480_40FPS (Perfil equilibrado, pool de 192 MB de VRAM)
02_Extreme_Emergency_512x384_35FPS (Modo ultra extremo, pool de 160 MB)
​Resultado do teste: Reprovada por apresentar travamentos durante a jogatina.
​[v1.4 - Reducao de RAM do Sistema e Alivio de CPU] (Testada - Reprovada / Travando Demais)
​Carregamento assincrono de mapa ativado (s.AsyncLoadingThreadEnabled=1) com
limite de tempo de atualizacao (2.0 ms) para reduzir travamentos ao dirigir.
​Otimizacao de animacoes distantes (a.URO.ForceInterpolation=1) e desativacao
de fisica de roupas (p.ClothPhysics=0) para aliviar processadores dual-core.
​Limpeza de memoria mais rapida (gc.TimeBetweenPurgingPendingKillObjects=15)
para evitar estouro de memoria em PCs com 4GB de RAM.
​Nivel de detalhe de esqueletos ajustado para 4 (r.SkeletalMeshLODBias=4).
​Resultado do teste: Reprovada por travar demais em areas mais exigentes.
​[v1.3 - Reducao Maxima de VRAM] (Aguardando teste)
​Reducao do pool fixo de texturas de 250 MB para 192 MB
(r.Streaming.PoolSize=192, r.Streaming.UseFixedPoolSize=1).
​Descarte agressivo de mips (r.Streaming.DropMips=1, r.Streaming.MipBias=3.5)
e limite de resolucao efetiva de textura em 480p (r.Streaming.MaxEffectiveScreenSize=480).
​Reducao de texturas fora do campo de visao (r.Streaming.HiddenPrimitiveScale=0.5),
formato de cor 32-bit mais leve (r.SceneColorFormat=3) e reflexos de ambiente
desativados (r.ReflectionEnvironment=0).
​Resolucao maxima de sombras reduzida para 16 (r.Shadow.MaxResolution=16).
​[v1.2 Beta - Edicao Ultra Potato] (Aguardando teste)
​Resolucao reduzida para 512x384 (4:3) com escala interna de 60%.
​Limite de FPS travado em 35 FPS (t.MaxFPS=35 / FrameRateLimit=35) para maior
estabilidade em processadores dual-core de entrada.
​Corte maximo de folhagem e grama (foliage.Enable=0, foliage.CullAll=1,
foliage.DiscardDataOnLoad=1, foliage.MinimumScreenSize=100.0).
​Desativacao de decals, reflexos de ambiente, iluminacao de ceu, sombras de
capsula, subsurface scattering e color grading.
​Reorganizacao do Engine.ini e Scalability.ini para eliminar parametros duplicados.
​[v1.1.0 - Lancamento Estavel (Atualizacao da 0.2.0-alpha)] (Testada - Base Aprovada)
​Primeira versao estavel sucedendo a 0.2.0-alpha, focada em Core i3, 4GB de RAM e Intel UHD 620.
​Resolucao fixa em 640x480 (escala interna de 60%) e trava em 40 FPS.
​Remocao de grama, densidade de vegetacao, sombras dinamicas e pos-processamento.
​5. PERMISSOES E LICENCA
​Copyright (c) techpaulo200. Todos os direitos reservados.
​Proibido reupar, espelhar ou redistribuir em outros sites, Discord ou portais de mods.
​Proibido modificar ou incluir em modpacks sem autorizacao expressa do autor.
​Proibida qualquer forma de monetizacao ou links com encurtadores pagos.
​Videos, testes e benchmarks no YouTube sao permitidos com creditos a techpaulo200
e link oficial: https://github.com/techpaulo200/StateOfDecay2-Ultimate-Potato-Config
​6. FALA DO AUTOR (PORTUGUES)
​Eu criei esse projeto na base do teste real em hardware modesto porque sei como
e frustrante o jogo engasgar ou cair o FPS bem na hora que a acao aperta. Cada
versao aqui nasceu de tentativa, erro e ajuste fino para deixar a experiencia
realmente jogavel em PCs com recursos limitados.