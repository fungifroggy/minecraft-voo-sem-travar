# Mods e ajustes

Tudo aqui é para **quem hospeda**. Os outros jogadores não precisam instalar nada. Mude uma coisa por vez.

| Mod | Decisão | Motivo |
|---|---|---|
| [C2ME](https://modrinth.com/mod/c2me-fabric) 0.4.0-alpha.0.30 | usar | zerou as travadas no voo simulado. É alfa: guarde uma cópia do mundo |
| [Im-Fast](https://modrinth.com/mod/im-fast) | esperar | tira o limite que puxa o avião de volta, mas ainda não testamos voando |
| Krypton, Lithium, Noisium, ModernFix, FerriteCore, ServerCore | manter | abriram junto com o C2ME, sem erro |
| Packet Fixer, VMP, ScalableLux | não pôr | nenhum erro nos registros justifica |

## Distant Horizons, para testar

No arquivo `DistantHorizons.toml` de quem hospeda:

- `limitIfServerUnhealthy = true`
- `pauseIfMovingQuickly = true`
- `playerBandwidthLimit = 200`
- `globalBandwidthLimit = 400`
- `enableAdaptiveTransferSpeed = true`

O [guia oficial](https://gitlab.com/distant-horizons-team/distant-horizons/-/wikis/1-user-guide/1-frequently-asked-questions/5-server-owners/Server-Owners) manda diminuir o envio quando aparece "Timed out". Os números são escolha nossa e **ainda não foram testados**.

## Conflitos

Nenhum dos mods instalados está na [lista oficial de incompatíveis](https://gitlab.com/distant-horizons-team/distant-horizons/-/wikis/1-user-guide/1-frequently-asked-questions/4-mod-support/Mod-Support) do Distant Horizons.
