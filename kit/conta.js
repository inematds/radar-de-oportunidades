/* A mesma conta de radar/conta.py. tests/test_radar.py compara as duas. */
const PADRAO = {taxa: 13.65, ir: 15, inflacao: 4.82, prazo: 10, rampa: 6, data: '23/12/2026'};
function espera(capital, taxa, ir, inflacao) {
  const bruto = taxa / 100, liquido = bruto * (1 - ir / 100), real = (1 + liquido) / (1 + inflacao / 100) - 1;
  const linha = r => ({taxa: r * 100, por_ano: capital * r, dobra: r > 0 ? Math.log(2) / Math.log(1 + r) : null});
  return {bruto: linha(bruto), liquido: linha(liquido), real: linha(real)};
}
function negocio(investimento, lucro, trabalho, rampa, premio, revenda, taxa, ir, prazo = PADRAO.prazo) {
  rampa = Math.ceil(rampa); // mês quebrado conta inteiro
  const liquido = taxa / 100 * (1 - ir / 100), minimo = investimento * (liquido + premio / 100) / 12 + trabalho;
  const m = Math.pow(1 + liquido, 1 / 12) - 1, sobra = investimento * revenda / 100;
  let parado = investimento, caixa = 0, soma = 0, volta = null, empate = null;
  for (let mes = 1; mes <= 360; mes++) {
    const ganho = lucro * (rampa ? Math.min(1, mes / rampa) : 1) - trabalho;
    parado *= 1 + m; caixa = caixa * (1 + m) + ganho; soma += ganho;
    if (volta === null && soma + sobra >= investimento) volta = mes;
    if (empate === null && caixa + sobra >= parado) empate = mes;
    if (volta && empate) break;
  }
  return {minimo_mes: minimo, paga_a_espera: lucro >= minimo && empate !== null && empate <= prazo * 12, falta_mes: Math.max(0, minimo - lucro), volta_meses: volta, empate_meses: empate};
}
if (typeof module !== 'undefined') module.exports = {PADRAO, espera, negocio};
