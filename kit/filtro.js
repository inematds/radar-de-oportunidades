/* O mesmo filtro de radar/filtro.py, para usar na página. tests/test_radar.py compara os dois. */
const TEXTOS = ['nome', 'quem_paga', 'problema', 'contra', 'sinal_de_parar'];
const NUMEROS = ['investimento', 'lucro_mes', 'trabalho_mes', 'capital_teste', 'prazo_teste_dias'];
const reais = v => 'R$ ' + Math.round(v).toString().replace(/\B(?=(\d{3})+(?!\d))/g, '.');
function site(url) {
  try { const u = new URL(url), h = u.hostname.toLowerCase(); return /^https?:$/.test(u.protocol) && h.includes('.') ? h.replace(/^www\./, '') : ''; } catch (e) { return ''; }
}
function motivoEspera(c, prazo) {
  if (c.falta_mes > 0) return 'faltam ' + reais(c.falta_mes) + ' por mês para ganhar do dinheiro parado';
  return 'o empate com o dinheiro parado ' + (c.empate_meses === null ? 'não acontece em 30 anos' : 'só vem em ' + c.empate_meses + ' meses') + ', e o prazo é de ' + prazo + ' anos';
}
function avalia(o, capital, teto, taxa, ir, premio = 0, prazo = PADRAO.prazo) {
  o = o && typeof o === 'object' ? o : {};
  const falta = TEXTOS.filter(c => typeof o[c] !== 'string' || o[c].trim().length < 3)
    .concat(NUMEROS.filter(c => typeof o[c] !== 'number' || !isFinite(o[c]) || o[c] < 0));
  const rampa = o.meses_ate_lucro === undefined ? PADRAO.rampa : o.meses_ate_lucro;
  if (typeof rampa !== 'number' || !(rampa >= 0 && rampa <= 120)) falta.push('meses_ate_lucro');
  const ev = Array.isArray(o.evidencias) ? o.evidencias : [];
  const sites = new Set(ev.filter(e => e && String(e.mostra || '').trim()).map(e => site(e.url)).filter(Boolean));
  if (sites.size < 2) falta.push('evidencias (2 sites diferentes, com o que cada um mostra)');
  const r = (veredito, motivo) => ({nome: String(o.nome || '(sem nome)'), veredito, motivos: [motivo]});
  if (falta.length) return r('VOLTA PARA A PESQUISA', 'falta: ' + falta.join(', '));
  if (o.investimento < 1) return r('VOLTA PARA A PESQUISA', 'investimento precisa ser maior que zero');
  const c = negocio(o.investimento, o.lucro_mes, o.trabalho_mes, rampa, premio, 0, taxa, ir, prazo), max = capital * teto / 100;
  if (!c.paga_a_espera) return r('NÃO PAGA A ESPERA', motivoEspera(c, prazo));
  if (o.investimento > capital) return r('NÃO CABE', 'o investimento passa do seu capital');
  if (o.capital_teste > max) return r('DIMINUA O TESTE', 'o teste passa do teto de ' + reais(max));
  if (o.prazo_teste_dias < 1 || o.prazo_teste_dias > 90) return r('DIMINUA O TESTE', 'o teste precisa caber em até 90 dias');
  return r('TESTE PEQUENO', 'teste de ' + reais(o.capital_teste) + ' em ' + o.prazo_teste_dias + ' dias; pare se: ' + o.sinal_de_parar);
}
/* Aceita a resposta inteira da IA: acha o trecho "[ { … } ]" mesmo com texto antes e depois. */
function lerLista(t) {
  const ini = [...t.matchAll(/\[\s*\{/g)].map(m => m.index), fim = [...t.matchAll(/\}\s*\]/g)].map(m => m.index + m[0].length).reverse();
  for (const i of ini) for (const f of fim) {
    if (f <= i) break;
    try { const l = JSON.parse(t.slice(i, f)); if (l.every(o => o && typeof o === 'object' && !Array.isArray(o))) return l; } catch (e) { /* tenta o próximo */ }
  }
  throw new Error('sem lista');
}

