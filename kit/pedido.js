/* Fonte única do pedido de varredura: a página e o comando "python3 -m radar pedido" leem daqui. */
const PEDIDO = `Você é o meu pesquisador de oportunidades. Eu tenho {CAPITAL} e não tenho pressa: enquanto você pesquisa, eu não gasto nada.
Assunto que eu conheço: {INTERESSE}. Onde: {CIDADE}. Posso dedicar {HORAS} horas por semana.

Trabalhe em quatro rodadas e me mostre o resultado de cada uma:
1. SINAIS. Procure na internet pessoas e empresas reclamando de um problema, pagando caro para resolver ou improvisando. Dê o link, a data e o que cada página mostra. Sem link, não conta.
2. CANDIDATAS. Junte os sinais em até 5 oportunidades que uma pessoa com IA consegue atender sem montar equipe. Diga quem paga.
3. CONTRA. Troque de lado: tente derrubar cada uma. Quem já faz isso, por que pode não dar certo, o que você não conseguiu confirmar.
4. TESTE. Para as que sobrarem, desenhe um teste pequeno: quanto gasta, em quantos dias, e o sinal que manda parar.

Regras: não invente número. Todo valor em dinheiro é estimativa sua e deve vir marcado assim, com a conta. Não recomende banco, produto financeiro nem investimento. Não contate ninguém. A decisão é minha.

No fim, escreva também aqui no chat uma lista neste formato, para eu colar no filtro (se você cria arquivos, salve como oportunidades.json):
[{"nome":"", "quem_paga":"", "problema":"", "evidencias":[{"url":"", "data":"", "mostra":""}], "investimento":0, "lucro_mes":0, "trabalho_mes":0, "meses_ate_lucro":0, "contra":"", "capital_teste":0, "prazo_teste_dias":0, "sinal_de_parar":"", "origem_dos_numeros":"estimativa da IA: a conta"}]
investimento = para montar de verdade. lucro_mes = o que sobra antes de pagar o meu trabalho. trabalho_mes = quanto vale o meu mês nesse negócio. meses_ate_lucro = quantos meses até chegar nessa sobra.`;
if (typeof module !== 'undefined') module.exports = {PEDIDO};
