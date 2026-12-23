# FALHAS (mais recente no topo)

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-23 | meses quebrados: a calculadora arredondava e o filtro não | arredondar para cima dentro da função da conta; teste com 5,2 e 5,5 | prompt |
| 2026-12-23 | filtro ignorava os meses até a sobra e guardava resultado velho | campo `meses_ate_lucro` (padrão 6) e refazer a cada mudança | prompt |
| 2026-12-23 | página quebrava no navegador (`PADRAO` declarado duas vezes) e os testes em Node não viam | teste carrega os três arquivos juntos, como a página | prompt |
| 2026-12-23 | sinal verde para negócio que não cabe no capital ou nunca empata | exigir que caiba e que empate no prazo (10 anos) | prompt |
