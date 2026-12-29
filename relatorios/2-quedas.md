# As quedas

**As quedas são um problema separado das travadas. A causa ainda não está provada.**

## O que acontece

O servidor pergunta "está aí?" a cada 15 segundos. Se a resposta não chega até a próxima pergunta, ele derruba o jogador com "Tempo esgotado". Isso está no código do Minecraft 1.21.1.

As sete quedas do dia tiveram essa mensagem. Também caiu quem estava parado na base, então voar não é condição para cair.

## O que sabemos

- Em uma das quedas, o servidor estava funcionando: recebeu uma mensagem do chat na hora. Quem jogava deste lado só a viu uns 10 segundos depois.
- Na gravação da rede, em quase três horas fora das quedas, não houve nenhum buraco até o roteador nem até a internet.
- Perto de um grupo de quedas, este lado levou de 5 a 14 segundos para alcançar o próprio roteador.
- Antes de uma das quedas, as mensagens chegavam com atraso crescente: 7, 10 e 13 segundos. Parece uma fila enchendo, mas não há gravação da rede nesse minuto.
- Pelo código, só a travada do servidor não deve derrubar ninguém: a resposta é tratada fora da linha principal do jogo.
- Os mods e as distâncias de visão eram os mesmos na noite anterior, que teve horas de jogo sem queda.
- Nenhum comando usado no jogo coincidiu com queda.
- Não houve crash no jogo.
- No teste com uma pessoa hospedando e outra jogando no mesmo PC, o servidor travou em terreno novo e ninguém caiu. Foram poucos minutos: reforça a suspeita da rede, mas não prova.

## Suspeitas

1. **Pausa na rede** de qualquer um dos lados, ou no Hamachi.
2. **Fila de envio cheia:** a visão de longe do Distant Horizons usa a mesma conexão da pergunta "está aí?". Se a fila passar de 15 segundos, o jogador cai. Contra essa ideia: em uma hora com muito mais dados passando, ninguém caiu.
3. **Bloqueador de anúncios deste lado,** que refazia a rede às vezes. Já foi ajustado, mas não está provado como causa.

## Sobre o TimeOutOut

O [TimeOutOut](https://modrinth.com/mod/timeoutout) 1.0.4 promete aumentar a espera. Pelo código, com a configuração padrão, ele **não deve evitar** a queda dos 15 segundos no 1.21.1. Aumentar `keepAlivePacketIntervalSeconds` para 60 pode ajudar em pausas curtas. Ainda vamos testar.

## Internet limitada: resultado parcial

Servidor e jogador ficaram em redes separadas, com 60 ms de ida e volta. O jogador voou 2 minutos e meio em cada limite, com o Distant Horizons mandando até 500 KB/s.

| Limite | Vezes testadas | Caiu? |
|---|---|---|
| 8 megabits | 2 | não |
| 4 megabits | 2 | não |
| 2 megabits | 1 | não |

Até aqui, só a internet lenta não derrubou ninguém. Faltam as repetições e o limite de 200 KB/s.

## Testes em andamento

1. Terminar o teste de internet limitada, com 500 e com 200 KB/s.
2. Cortar a rede por 16 e por 35 segundos, com e sem o TimeOutOut.
3. Congelar o servidor com o jogador no mesmo PC. Se cair, o problema é do servidor. Se não cair, está no caminho.
