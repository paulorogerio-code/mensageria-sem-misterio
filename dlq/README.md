# DLQ, a fila dos problemas

DLQ é a fila para onde vão mensagens que falharam várias vezes. Ela não é uma lixeira para esquecer o erro. É um lugar para investigar sem travar o restante do sistema.

Pergunta importante: depois de corrigir o problema, como essas mensagens voltam a ser processadas sem duplicar pedido ou cobrança?
