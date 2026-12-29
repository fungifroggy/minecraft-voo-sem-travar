# Juntar os mundos sem perder construções

**Dá para gerar em uma cópia e depois levar só o terreno novo para o mundo atual.** O programa nunca troca um chunk pronto do destino.

## Prova em cópias

Simulamos 167 obras feitas depois da cópia, com baús e entidades, e juntamos os mundos.

| Conferência | Resultado |
|---|---|
| Obras completas | 167 de 167 |
| Chunks prontos que já existiam | 69.987 de 69.987 iguais |
| Outros arquivos do mundo | 230 iguais |
| Chunks novos | 9.693 |
| Entidades repetidas | nenhuma |

## Prova com o mundo grande

Juntamos os 10.000 blocos em uma cópia do mundo que já estava sendo jogado.

| Conferência | Resultado |
|---|---|
| Chunks novos | 1.171.283 |
| Chunks prontos mantidos como estavam | 394.709 |
| Chunks visitados comparados | 22.418 de 22.418 iguais |
| Baús e máquinas nesses chunks | todos iguais |

## Regras

- A semente e a versão precisam ser as mesmas. O programa confere e para se não forem.
- Os mods de terreno também precisam ser os mesmos. **Isso o programa não confere.**
- O destino tem que ser o mundo **mais novo**. Ninguém joga até a troca terminar.
- Não copie o arquivo do Distant Horizons por cima do outro: ele não conhece as obras novas.

## Limites

- Só leva o mundo normal. Nether e End ficam como estão.
- Árvores podem sair cortadas na emenda.
- Falta olhar as emendas dentro do jogo.
