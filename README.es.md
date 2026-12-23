# Radar de Oportunidades: la IA busca un negocio mientras tu dinero espera

[![Radar de Oportunidades](guia/assets/banner-es.jpg)](https://inematds.github.io/radar-de-oportunidades/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Radar de Oportunidades es un kit gratuito para quienes tienen dinero ahorrado y piensan abrir un negocio. Invierte el orden habitual. Antes de gastar en un local, remodelarlo y comprar inventario, calculas cuánto rinde tu dinero mientras esperas, usas la IA para buscar problemas reales que alguien está dispuesto a pagar por resolver y pasas cada idea por un filtro. Solo pones a prueba, a pequeña escala, la idea que deja más que esperar. Para usar la calculadora basta con un navegador. Para la búsqueda, necesitas una IA que pueda investigar en internet. El kit no recomienda bancos ni inversiones y no promete resultados.

**Instrucciones para pegar en tu IA (Claude Code o Codex):**

> Lee el repositorio https://github.com/inematds/radar-de-oportunidades (el README y la skill en .claude/skills/varredura). Explícame en palabras sencillas qué hace y qué no promete. No instales ni cambies nada hasta que te dé permiso. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Después pregúntame qué tema conozco, en qué ciudad estoy, cuánto dinero tengo para esto y cuántas horas por semana puedo dedicarle, y haz la búsqueda completa.

## 📖 Guía de uso

- Guía completa: **https://inematds.github.io/radar-de-oportunidades/guia/es/**
- Calculadora en el navegador: **https://inematds.github.io/radar-de-oportunidades/kit/**

La calculadora, los comandos y los ejemplos muestran sus resultados en portugués.

**¿Dónde descargarlo?** Puedes descargarlo directamente de este repositorio, https://github.com/inematds/radar-de-oportunidades. No hay instalador.

## Las tres perspectivas

| Perspectiva | Dónde | Qué incluye |
|---|---|---|
| **Roadmap** (entender) | [la guía](https://inematds.github.io/radar-de-oportunidades/guia/es/) | por qué dejar el dinero donde está compite con abrir un negocio, las 3 partes y las dudas |
| **Playbook** (construir desde cero) | [PLAYBOOK.es.md](PLAYBOOK.es.md) | de una carpeta vacía a la primera búsqueda con resultados filtrados |
| **Kit** (las piezas listas para usar) | este repositorio | calculadora, instrucciones, skill y filtro, con 13 pruebas |

---

## Instalación técnica

Probado en Ubuntu 24.04 con Python 3.12, el 23/12/2026. Solo requiere Python (3.9 o posterior), sin dependencias. Node es opcional y sirve para la prueba que compara la página con el programa.

```bash
git clone https://github.com/inematds/radar-de-oportunidades.git && cd radar-de-oportunidades
python3 -m unittest discover -s tests                 # 13 pruebas
python3 -m radar conta --capital 2000000              # cuánto rinde el dinero mientras esperas
python3 -m radar negocio --investimento 1000000 --lucro-mes 30000 --trabalho-mes 10000 --rampa 12
python3 -m radar pedido --interesse "padarias" --cidade "Curitiba" --capital 200000 --horas 10
python3 -m radar filtro exemplos/padarias/oportunidades.json --capital 200000
```

Las tasas predeterminadas del 23/12/2026 son CDI 13,65% (Banco Central, serie 4389) e IPCA de 12 meses 4,82% (IBGE, tabla 7060, hasta nov/2026). Estas tasas cambian. Ingresa las de hoy con `--taxa` y `--inflacao`.

### Cómo funciona el cálculo

- **Rendimiento neto** = tasa × (1 − impuesto). El impuesto de 15% aplica a plazos de más de 2 años. Para plazos más cortos es mayor.
- **Poder adquisitivo** = (1 + rendimiento neto) ÷ (1 + inflación) − 1.
- **Mínimo mensual del negocio** = inversión × (rendimiento neto + prima de riesgo) ÷ 12 + el valor de tu trabajo.
- **Empate** = el mes en que lo que ya generó el negocio, incluido el rendimiento de esas ganancias, alcanza el monto que habrías acumulado dejando el dinero donde estaba.
- El cálculo supone una tasa constante, un impuesto anual sobre el rendimiento y cero comisiones.

### Los veredictos del filtro

| Veredicto | Cuándo |
|---|---|
| `VOLTA PARA A PESQUISA` (Vuelve a investigar) | falta un campo o no hay evidencia de 2 sitios distintos |
| `NÃO PAGA A ESPERA` (Rinde menos que esperar) | la ganancia estimada queda por debajo del mínimo mensual |
| `NÃO CABE` (Supera tu presupuesto) | la inversión supera tu capital |
| `DIMINUA O TESTE` (Reduce el alcance de la prueba) | la prueba supera el 2% del capital (`--teto-teste`) o dura más de 90 días |
| `TESTE PEQUENO` (Prueba a pequeña escala) | cumple todos los criterios. El filtro no abre los enlaces ni evalúa la estimación, así que el resultado no ofrece garantías |

### Archivos

| Archivo | Para qué sirve |
|---|---|
| `kit/index.html`, `kit/conta.js` | la calculadora en el navegador |
| `kit/pedido.js` | la fuente única de las instrucciones de búsqueda que usan la página y el comando |
| `radar/conta.py`, `radar/filtro.py` | el cálculo y el filtro |
| `.claude/skills/varredura/SKILL.md` | los pasos que sigue la IA |
| `exemplos/padarias/` | una búsqueda real del 23/12/2026, con enlaces |
| `tests/test_radar.py` | el conjunto de pruebas |

### Qué cubren las pruebas

La simulación de R$ 2 millones, una inflación superior al rendimiento, el mínimo mensual del negocio, el empate después de recuperar la inversión, un negocio que nunca logra empatar, datos de entrada inválidos, la coincidencia entre los cálculos de la página y del programa, todos los veredictos, dos enlaces del mismo sitio, un enlace falso, un campo vacío, las instrucciones con los datos completos y un archivo inválido.

## El proceso, de principio a fin

🧠 tú (o la sesión con Nei) · ⚙️ script · 🤖 IA

1. 🧠 Consulta la tasa y la inflación de hoy en el Banco Central y el IBGE.
2. ⚙️ Calcula cuánto rinde tu dinero mientras esperas con `python3 -m radar conta --capital <valor>`.
3. ⚙️ Genera las instrucciones con `python3 -m radar pedido --interesse "<assunto>" --capital <valor>`.
4. 🤖 Ejecuta la búsqueda con la skill usando `claude "Use a skill varredura"`. El resultado se guarda en `oportunidades.json`.
5. ⚙️ Filtra los resultados con `python3 -m radar filtro oportunidades.json --capital <valor>`.
6. 🧠 Abre los enlaces, habla con posibles clientes y decide si haces la prueba.
7. ⚙️ Si cambias algo en el kit, ejecuta `python3 -m unittest discover -s tests` y `git push` (GitHub Pages publica los cambios).

## Licencia

MIT.