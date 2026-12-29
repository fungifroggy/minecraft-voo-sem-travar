# Mods e ajustes

Analisamos os 90 mods pelo código, pelos registros e pelos relatos de outras pessoas. **Nenhum está provado como causa das quedas.** Mude uma coisa por vez e guarde uma cópia do mundo.

| Mod | Decisão | Motivo |
|---|---|---|
| [C2ME](https://modrinth.com/mod/c2me-fabric) 0.4.0-alpha.0.30 | usar | zerou as travadas no voo simulado. É alfa: guarde uma cópia do mundo |
| [Im-Fast](https://modrinth.com/mod/im-fast) | esperar | tira o limite que puxa o avião de volta, mas ainda não testamos voando |
| Krypton, Lithium, Noisium, ModernFix, FerriteCore, ServerCore | manter | abriram junto com o C2ME, sem erro |
| [TimeOutOut](https://modrinth.com/mod/timeoutout) 1.0.4 | esperar | pelo código, o padrão não deve evitar a queda dos 15 segundos |
| Packet Fixer, VMP, ScalableLux | não pôr | nenhum erro nos registros justifica |

## O que achamos nos mods instalados

| Mod | O que achamos | Prova | Sugestão |
|---|---|---|---|
| ssdh 1.0.3 | não combina com o Distant Horizons 3.5.0: refez a paisagem de longe 19 vezes, 10 só por entrar ou sair do Nether | registros | testar sem ele |
| Him 3.0.0 | com o jogador no Nether, aparece no mundo normal e pode obrigar o servidor a carregar terreno na hora | código | testar sem ele |
| Better Caves 3.1.6 | guarda dados de cada chunk e nunca apaga | código | manter; a 3.1.7 no Modrinth parece ser um arquivo de desenvolvimento, não atualizar |
| Lithium 0.15.4 | pode prender chunks na memória ([relato 783](https://github.com/CaffeineMC/lithium/issues/783)) | relato na mesma versão | manter; testar `mixin.world.game_events.dispatch=false` |
| Let's Do Foundation 1.1.3 | pode fechar o jogo com a placa suspensa | conserto na 1.1.5 | atualizar no PC de todos |
| Immersive Aircraft e Man of Many Planes | não achamos pedido para carregar terreno; o peso vem da velocidade | código | manter |
| Create Reforged 6.0.10.4 | as travadas já existiam antes dele | registros | manter |

**Não tire mods de terreno de um mundo em uso.** Isso pode estragar o mapa.

## Distant Horizons, para testar

No arquivo `DistantHorizons.toml` de **quem hospeda**:

- `playerBandwidthLimit = 200`
- `globalBandwidthLimit = 400`

No PC de **quem entra**:

- `enableAdaptiveTransferSpeed = true`

**Correção:** antes, esta página mandava ligar essa última opção em quem hospeda. Lá ela não faz efeito. Também sugeria estas duas, que tiramos da lista:

- `limitIfServerUnhealthy`: pode pausar o Distant Horizons quase o tempo todo.
- `pauseIfMovingQuickly`: em quem hospeda, só olha a câmera do dono do mundo.

O [guia oficial](https://gitlab.com/distant-horizons-team/distant-horizons/-/wikis/1-user-guide/1-frequently-asked-questions/5-server-owners/Server-Owners) manda diminuir o envio quando aparece "Timed out". Os números são escolha nossa e **ainda não foram testados**.

## Conflitos

O ssdh tem o problema descrito acima. Fora ele, nenhum dos mods instalados está na [lista oficial de incompatíveis](https://gitlab.com/distant-horizons-team/distant-horizons/-/wikis/1-user-guide/1-frequently-asked-questions/4-mod-support/Mod-Support) do Distant Horizons.
