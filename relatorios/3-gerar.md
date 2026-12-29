# Como gerar o terreno

**Guarde uma cópia do mundo antes de tudo.**

## O que usamos

Um servidor dedicado com os mesmos mods de terreno do mundo, mais:

- Distant Horizons 3.5.0, com `INTERNAL_SERVER` e `CHUNKS_ONLY`
- C2ME 0.4.0-alpha.0.30, que usa todos os núcleos

O comando é `/dh pregen start minecraft:overworld X Z RAIO`, com o raio em chunks. Ele cria o terreno e a visão de longe de uma vez só.

## Medidas em um Ryzen 5 4600G

| Modo | Chunks por segundo |
|---|---|
| Chunky com C2ME, sem visão de longe, 8 threads | 58 |
| Distant Horizons com C2ME, 8 threads | 36 a 49 |

Com 12 threads e o mundo grande, o ritmo ficou entre uns 50 e 150.

**Resultado do mundo de 5.000 blocos:** 394.709 chunks prontos, 7,3 GB, e o processador não passou de 70 graus. Nenhum chunk antigo sumiu.

**Resultado do mundo de 10.000 blocos:** partiu do mundo de 5.000 e levou mais 4 horas e meia, a uns 74 chunks por segundo no fim. O processador não passou de 71 graus. São uns 1,57 milhão de chunks prontos.

O pacote para enviar, com o mundo compactado, ficou com 23,9 GB. Quem recebe precisa de uns 60 GB livres para baixar e extrair.

| Raio em volta da base | Tamanho |
|---|---|
| 5.000 blocos | 7,3 GB, medido |
| 10.000 blocos | 26 GB, medido |

## Cuidados que aprendemos

- **O Distant Horizons pula onde já tem visão de longe,** mesmo que o terreno não exista. Tire o `DistantHorizons.sqlite` antigo da pasta `data` do mundo e guarde.
- **`/dh pregen` só existe em servidor dedicado.** Em mundo aberto para LAN, use o Chunky, com o Distant Horizons fora da pasta de mods enquanto gera.
- **Memória:** com 16 GB no PC, 9 GB para o Java apertou o resto. Com 7 GB ficou bom.
- **Vilas do Towns and Towers:** o jogo deu 829 avisos ao montar um tipo de vila (`village_swedish`). Ela pode ter pedaços faltando. Ainda não olhamos no jogo.
- **Os minérios do Create aparecem no terreno novo:** o zinco estava em quase todos os chunks da amostra.

## Gerar no próprio PC, com o Chunky

1. Guarde uma cópia do mundo e tire o Distant Horizons da pasta de mods.
2. Abra o mundo para LAN com comandos ligados.
3. Digite `/chunky world minecraft:overworld`, `/chunky center X Z`, `/chunky radius 5000` e `/chunky start`.
4. Para parar e voltar: `/chunky pause` e `/chunky continue`.
5. No fim, coloque o Distant Horizons de volta.

Este último caminho só foi testado em servidor sem tela.
