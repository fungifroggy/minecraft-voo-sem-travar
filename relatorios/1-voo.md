# O voo

**O servidor trava porque precisa criar terreno novo enquanto o avião anda. Com o terreno pronto, ou com o C2ME, as travadas foram a zero no teste.**

## Como foi o teste

- Servidor sem tela, com os mods e as configurações do mundo de verdade.
- Dois jogadores simulados, lado a lado, a 21 blocos por segundo.
- As mesmas três rotas, por 50 segundos cada, sempre em uma cópia nova.
- Travada é quando o servidor passa mais de meio segundo sem atualizar.

## Resultado

| Situação | Travadas | Tempo travado | Chunks prontos à frente |
|---|---|---|---|
| Terreno novo, visão 16 | 30 / 1 / 6 | 31 / 1 / 6 s | 6,9 / 5,8 / 5,2 |
| Terreno novo, repetido três horas depois | 31 / 1 / 6 | 31 / 1 / 7 s | 5,9 / 5,6 / 5,2 |
| Terreno novo, visão 10 | 30 / 1 / 8 | 33 / 1 / 8 s | 5,6 / 4,4 / 4,0 |
| Terreno novo, Distant Horizons gerando | 26 / 1 / 6 | 33 / 1 / 8 s | 6,8 / 4,6 / 4,8 |
| **Terreno pronto, visão 16** | **0 / 0 / 0** | **0 s** | 15,7 / 16 / 16 |
| **Mundo de 5.000 blocos, nove voos em outras três rotas** | **0 em todos** | **0 s** | 16 |
| **Mundo de 10.000 blocos, três voos perto da borda** | **0 em todos** | **0 s** | 16 |
| **Terreno novo com C2ME** | **0 / 0 / 0** | **0 s** | 10,4 / 16 / 15,6 |
| **C2ME com o Distant Horizons gerando** | **0 / 0 / 0** | **0 s** | 8,4 / 14,2 / 13,7 |

- **A rota faz diferença:** repetir na ordem inversa deu o mesmo resultado. Não era só o servidor esquentando.
- **Baixar a visão não ajudou.** Dá para continuar com 16.

## Por que o avião é puxado de volta

Quando os movimentos ficam presos e chegam todos juntos, o servidor acha que o avião andou rápido demais e recusa. O aviso no registro é "moved too quickly".

| Tempo preso | O avião andou | Puxado de volta |
|---|---|---|
| 0,25 s | 5,3 blocos | nada |
| 0,5 s | 10,5 blocos | 1 bloco |
| 2 s | 42 blocos | 32,5 blocos |
| 3 s | 63 blocos | 53,5 blocos |

Nos registros do jogo de verdade, 580 de 629 avisos (92%) vieram até 15 segundos depois de uma travada do servidor. Já acontecia com barco, antes de existir avião no mundo.

Pelo código, quem hospeda não é puxado de volta. Por isso o dono do mundo pode nem perceber o problema.

Uma pausa na rede também prende os movimentos. Por isso, terreno pronto tira as travadas, mas não todos os puxões.

## Dentro do jogo, com uma pessoa hospedando

Uma pessoa hospedou e a outra voou, com dois jogos abertos no mesmo PC. Cada voo durou 50 segundos, a uns 21 blocos por segundo.

| Voo | Avisos de travada | Puxões | Quedas |
|---|---|---|---|
| **Mundo gerado, três rotas** | **0** | **0** | 0 |
| Terreno novo, primeira rota | 2 | 5 | 0 |
| Terreno novo, segunda rota | 2 | 5 | 0 |

O voo foi em modo espectador, não com o avião de verdade. O jogo só avisa atrasos acima de 2 segundos.

## Limites

- Os voos nos mundos de 5.000 e de 10.000 blocos foram com o Distant Horizons desligado e em lugares diferentes dos voos em terreno novo.
- O PC do teste não é o de quem hospeda. Compare as situações, não os números exatos.

Não testamos a rede de verdade nem o Hamachi.
