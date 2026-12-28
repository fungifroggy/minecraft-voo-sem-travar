# As quedas

**As quedas são um problema separado das travadas. A causa ainda não está provada.**

## O que acontece

O servidor pergunta "está aí?" a cada 15 segundos. Se a resposta não chega até a próxima pergunta, ele derruba o jogador com "Tempo esgotado". Isso está no código do Minecraft 1.21.1.

As sete quedas do dia tiveram essa mensagem. Também caiu quem estava parado na base, então voar não é condição para cair.

## O que sabemos

- Em uma das quedas, o servidor estava funcionando: recebeu uma mensagem do chat na hora. Quem jogava deste lado só a viu uns 10 segundos depois.
- Na gravação da rede, em quase três horas fora das quedas, não houve nenhum buraco até o roteador nem até a internet.
- Perto de um grupo de quedas, este lado levou de 5 a 14 segundos para alcançar o próprio roteador.
- Não houve crash no jogo.

## Suspeitas

1. **Pausa na rede** de qualquer um dos lados, ou no Hamachi.
2. **Fila de envio cheia:** a visão de longe do Distant Horizons usa a mesma conexão da pergunta "está aí?". Se a fila passar de 15 segundos, o jogador cai, mesmo com a internet boa.
3. **Bloqueador de anúncios deste lado,** que refazia a rede às vezes. Já foi ajustado, mas não está provado como causa.

## Próximo teste

Servidor e jogador no mesmo PC, sem internet no meio. Se cair igual, o problema é do servidor. Se não cair, está no caminho.
