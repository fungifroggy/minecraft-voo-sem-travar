# Minecraft: voar sem travar

Como descobrimos por que o servidor travava quando alguém voava de avião, e o que resolveu nos testes.

**[Ler a página com os relatórios](https://fungifroggy.github.io/minecraft-voo-sem-travar/)**

Cenário: Minecraft 1.21.1 Fabric, uns 90 mods, Distant Horizons 3.5.0, Create e aviões do Immersive Aircraft. Um amigo hospeda o mundo por LAN aberta, e os outros entram pelo Hamachi.

## Resumo

| Problema | Causa | O que fazer |
|---|---|---|
| O servidor trava quando alguém voa | precisa criar terreno novo sem parar | gerar o terreno antes ou usar o C2ME: **zero travadas no teste** |
| O avião é puxado de volta | os movimentos chegam acumulados, e o servidor recusa | menos travadas ajudam; pausas de rede ainda causam isso |
| "Tempo esgotado" | a conexão fica uns 15 segundos sem resposta | **causa ainda não provada** |

### Voo de 50 segundos, em três rotas

| Situação | Tempo travado |
|---|---|
| Terreno novo, visão 16 | 31 s, 1 s e 6 s |
| Terreno novo, visão 10 | 33 s, 1 s e 8 s |
| **Terreno já gerado, visão 16** | **0 s, 0 s e 0 s** |
| **Terreno novo com C2ME, visão 16** | **0 s, 0 s e 0 s** |

Os testes foram em servidor sem tela, com jogadores simulados e sem internet no meio. Servem para comparar, não para prever o número exato em outro PC.

## Prós de gerar o mundo antes

- **Voo sem travada:** nas três rotas do teste, o tempo travado caiu para zero.
- **Mais terreno pronto à frente:** uns 16 chunks, contra 5 a 7 no terreno novo.
- **Menos peso para quem hospeda:** o PC não cria terreno durante o jogo.
- **Trabalho feito uma vez só:** fora da hora de jogar, e pode ser em outro PC.
- **Visão de longe pronta:** o Distant Horizons já sai preenchido. Copiar isso para cada jogador ainda está em teste.
- **Dá para parar e continuar:** a geração segue de onde estava.
- **Mesmo mundo:** a semente é a mesma, e as construções ficaram intactas nos testes em cópias.

## Contras

- **Espaço:** uns 8 GB até 5.000 blocos da base e uns 35 GB até 10.700, pela nossa conta.
- **Tempo:** leva horas e usa o processador inteiro.
- **Tem limite:** fora da área gerada, a travada volta. Por isso vale usar o C2ME junto.
- **Fica fixo:** se mudar os mods de terreno depois, o que já foi gerado não muda.
- **Não corrige quedas de conexão.**

## Relatórios

1. [O voo](relatorios/1-voo.md)
2. [As quedas](relatorios/2-quedas.md)
3. [Como gerar o terreno](relatorios/3-gerar.md)
4. [Juntar os mundos sem perder construções](relatorios/4-juntar.md)
5. [Mods e ajustes](relatorios/5-mods.md)
6. [Mesa de esquemas do Create](relatorios/6-mesa-de-esquemas.md)

## Ferramentas

Em Python, na pasta [`ferramentas`](ferramentas). **Feche o jogo e guarde uma cópia do mundo antes de usar.** Sem `--aplicar`, os três primeiros só contam, sem mudar nada.

| Programa | Para que serve |
|---|---|
| `juntar_lod.py ORIGEM DESTINO` | leva a visão de longe para o outro mundo; rodar antes do `juntar.py` |
| `juntar.py ORIGEM DESTINO` | leva só o terreno que falta no destino |
| `lod_jogador.py GERADO MUNDO JOGADOR` | completa a visão de longe no PC de um jogador |
| `corrige_mesa_esquema.py ORIGINAL NOVO` | arruma a tela da mesa de esquemas; precisa de Pillow e NumPy |

Testados em Linux, com Minecraft 1.21.1 e Distant Horizons 3.5.0.

## O que falta testar

- O mundo grande, que ainda está sendo gerado.
- As quedas, com servidor e jogador no mesmo PC.
- O resultado dentro do jogo, com todo mundo jogando.

## O que não está aqui

Mundo, mods e texturas não estão no projeto. Baixe cada mod na página do autor. Este projeto não é oficial e não tem ligação com a Mojang, a Microsoft nem os autores dos mods.

Licença dos programas e textos: MIT. A fonte da página é a [Monocraft](https://github.com/IdreesInc/Monocraft), licença OFL.
