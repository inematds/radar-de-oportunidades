# Radar de Oportunidades: la IA busca un negocio mientras tu dinero espera

[![Radar de Oportunidades](guia/assets/banner-es.jpg)](https://inematds.github.io/radar-de-oportunidades/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

Radar de Oportunidades es un kit gratuito para quienes tienen dinero ahorrado y piensan abrir un negocio. Invierte el orden habitual. Antes de pagar por un local, acondicionarlo y comprar inventario, calculas cuánto rinde tu dinero mientras esperas, usas la IA para buscar problemas reales que alguien esté dispuesto a pagar por resolver y pasas cada idea por un filtro. Solo pruebas a pequeña escala la idea que te deja más que esperar. Para el cálculo y el filtro basta con un navegador. Para la búsqueda necesitas una IA que pueda investigar en internet. El kit no recomienda bancos ni inversiones y no promete resultados.

**Solicitud para pegar en tu IA (Claude Code o Codex)**

> Lee el repositorio https://github.com/inematds/radar-de-oportunidades (el README y la skill en .claude/skills/varredura). Explícame con palabras sencillas qué hace y qué no promete. No instales ni cambies nada hasta que te dé el sí. Cuando te lo dé, descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Luego pregúntame qué tema conozco, en qué ciudad vivo, cuánto dinero tengo para esto y cuántas horas por semana puedo dedicarle. Después haz la búsqueda completa.

## 📖 Guía de uso

- [Guía completa](https://inematds.github.io/radar-de-oportunidades/guia/es/)
- [Calculadora en el navegador](https://inematds.github.io/radar-de-oportunidades/kit/). La calculadora, los comandos y los ejemplos muestran sus resultados en portugués.

**¿Dónde descargarlo?** El kit se descarga directamente de este repositorio, https://github.com/inematds/radar-de-oportunidades, y se usa sin instalador.

## Las tres perspectivas

| Perspectiva | Dónde | Qué incluye |
|---|---|---|
| **Roadmap** (entender) | [la guía](https://inematds.github.io/radar-de-oportunidades/guia/es/) | por qué el rendimiento de tus ahorros compite con el del negocio, las 3 partes y las dudas |
| **Playbook** (construir desde cero) | [PLAYBOOK.es.md](PLAYBOOK.es.md) | desde una carpeta vacía hasta la primera búsqueda con resultados filtrados |
| **Kit** (las piezas listas para usar) | este repositorio | calculadora, solicitud, skill y filtro, con 16 pruebas |

## Cuánto cuesta

La guía, la calculadora y el filtro son gratis y el kit no cobra por el uso. Solo la búsqueda usa IA: necesitas una que pueda buscar en internet, y esta consume el límite de tu plan. Consulta el precio de la suscripción en el sitio oficial.

- **🧠 IA:** Busca problemas reales en internet, incluye enlaces, arma las ideias y trata de descartar cada una. Consume el límite de tu plan.
- **⚙️ Programa, sin IA:** El cálculo de la espera, el texto de la instrucción y el filtro. Funcionan en el navegador o en la computadora, sin consumir IA.

## Qué incluye el kit

Este kit te ayuda a comparar una idea de negocio con tu dinero sin usar, buscar problemas reales con la IA y separar lo que merece una prueba pequeña. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Cálculo de la espera](kit/conta.js)**: te muestra cuánto rinde el dinero sin usar: en bruto, después del impuesto y descontada la inflación. Es una simulación con tasa constante.
- **[Referencia del negocio](kit/index.html)**: calcula cuánto te tiene que quedar al mes y en cuántos meses el negocio te daría lo mismo que dejar el dinero sin usar.
- **[Instrucción de búsqueda](kit/pedido.js)**: guía a la IA en cuatro rondas: encontrar señales con enlace, reunir ideas, poner en duda cada una y diseñar una prueba.
- **[Filtro de ideas](kit/filtro.js)**: revisa los campos, si hay dos sitios distintos y los números. Da un veredicto con su motivo, pero no abre los enlaces.
- **[Receta para la IA (en portugués)](.claude/skills/varredura/SKILL.md)**: guía a la IA de principio a fin: pregunta lo que falta, hace el cálculo, investiga, guarda la lista y muestra el filtro.

**Qué más incluye**

- **[Programa para la computadora](radar/)**: hace el cálculo, la referencia, la instrucción y el filtro mediante comandos. Permite cambiar el tope de la prueba y la prima por riesgo. Requiere Python.
- **[Ejemplo de las panaderías](exemplos/padarias/)**: muestra una búsqueda del 23 de diciembre de 2026, con enlaces, cinco ideas y filtro. Los montos de las ideas, en reales brasileños, son estimaciones de la IA.
- **[Playbook](PLAYBOOK.es.md)**: te enseña a armar el kit desde la carpeta vacía hasta la primera búsqueda, con instrucciones para la IA y verificaciones. Está en tres idiomas.
- **[Pruebas automáticas](tests/test_radar.py)**: verifican los cálculos, los veredictos y que la página y el programa lleguen al mismo resultado. Esa comparación requiere Node.

---

## Instalación técnica

Probado en Ubuntu 24.04 con Python 3.12, el 23/12/2026. Solo requiere Python (3.9 o posterior), sin dependencias. Node es opcional y se usa para la prueba que compara la página con el programa.

```bash
git clone https://github.com/inematds/radar-de-oportunidades.git && cd radar-de-oportunidades
python3 -m unittest discover -s tests                 # 16 pruebas
python3 -m radar conta --capital 2000000              # cuánto rinde el dinero mientras esperas
python3 -m radar negocio --investimento 1000000 --lucro-mes 30000 --trabalho-mes 10000 --rampa 12
python3 -m radar pedido --interesse "padarias" --cidade "Curitiba" --capital 200000 --horas 10
python3 -m radar filtro exemplos/padarias/oportunidades.json --capital 200000
```

Las tasas predeterminadas del 23/12/2026 son CDI de 13,65% (Banco Central, serie 4389) e IPCA de 12 meses de 4,82% (IBGE, tabla 7060, hasta nov/2026). Estas tasas cambian. Ingresa las de hoy con `--taxa` y `--inflacao`.

### Cómo funciona el cálculo

- **Rendimiento neto** = tasa × (1 − impuesto). El impuesto de 15% se aplica a plazos superiores a 2 años. Para plazos más cortos, es mayor.
- **Poder adquisitivo** = (1 + rendimiento neto) ÷ (1 + inflación) − 1.
- **Mínimo mensual del negocio** = inversión × (rendimiento neto + prima de riesgo) ÷ 12 + el valor de tu trabajo.
- **Compensa la espera** = alcanza el mínimo **y** se iguala con lo que tendrías si dejaras rendir el dinero en un máximo de 10 años. Puedes cambiar ese plazo del kit con `--prazo`. El cálculo incluye los meses que tarda el negocio en alcanzar su ganancia mensual plena. El valor predeterminado es 6.
- **Empate** = el mes en que las ganancias acumuladas del negocio, incluidos los rendimientos que generaron, igualan lo que tendrías si hubieras dejado rendir el dinero.
- El cálculo supone una tasa constante, un impuesto anual sobre el rendimiento y cero comisiones.

### Los veredictos del filtro

| Veredicto | Cuándo se aplica |
|---|---|
| `VOLTA PARA A PESQUISA` (vuelve a investigar) | falta un campo o no hay evidencia de 2 sitios distintos |
| `NÃO PAGA A ESPERA` (no compensa la espera) | la ganancia estimada queda por debajo del mínimo mensual o el empate no llega dentro del plazo |
| `NÃO CABE` (supera tu presupuesto) | la inversión supera tu capital |
| `DIMINUA O TESTE` (reduce la escala de la prueba) | la prueba supera el 2% del capital (`--teto-teste`) o los 90 días |
| `TESTE PEQUENO` (prueba a pequeña escala) | cumple todos los criterios. El filtro comprueba esos criterios sin abrir los enlaces ni evaluar la estimación, así que el veredicto no garantiza el resultado |

### Archivos

| Archivo | Para qué sirve |
|---|---|
| `kit/index.html`, `kit/conta.js`, `kit/filtro.js` | página para hacer el cálculo, generar la solicitud y usar el filtro en el navegador |
| `kit/pedido.js` | fuente única de la solicitud de búsqueda, que usan tanto la página como el comando |
| `radar/conta.py`, `radar/filtro.py` | el cálculo y el filtro |
| `.claude/skills/varredura/SKILL.md` | las instrucciones que sigue la IA |
| `exemplos/padarias/` | una búsqueda real del 23/12/2026, con enlaces |
| `tests/test_radar.py` | el conjunto de pruebas |

### Qué cubren las pruebas

La simulación de R$ 2 millones, la inflación superior al rendimiento, el mínimo mensual del negocio, el empate después de recuperar la inversión, un negocio que nunca llega al empate, entradas inválidas, un negocio que supera el mínimo pero no llega al empate dentro del plazo, la coincidencia de los cálculos y veredictos de la página con los del programa, todos los veredictos, dos enlaces del mismo sitio, un enlace falso, un campo vacío, una solicitud con los datos completos y un archivo inválido.

## El proceso, de principio a fin

🧠 tú (o la sesión con Nei) · ⚙️ script · 🤖 IA

1. 🧠 Consulta la tasa y la inflación vigentes en el Banco Central y el IBGE.
2. ⚙️ Calcula cuánto rinde tu dinero mientras esperas con `python3 -m radar conta --capital <valor>`.
3. ⚙️ Genera la solicitud con `python3 -m radar pedido --interesse "<assunto>" --capital <valor>`.
4. 🤖 Ejecuta la búsqueda con la skill mediante `claude "Use a skill varredura"`. Se genera `oportunidades.json`.
5. ⚙️ Filtra los resultados con `python3 -m radar filtro oportunidades.json --capital <valor>`.
6. 🧠 Abre los enlaces, habla con posibles clientes y decide si haces la prueba.
7. ⚙️ Si cambias algo en el kit, ejecuta `python3 -m unittest discover -s tests` y `git push` (GitHub Pages publica los cambios).

## Licencia

MIT.