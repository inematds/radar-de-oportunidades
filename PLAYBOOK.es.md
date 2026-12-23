# Playbook: del dinero inmovilizado a la primera prueba, partiendo de una carpeta vacía

## 1. Lo que vas a construir

Un radar personal con una calculadora que te dice cuánto tiene que rendir un negocio, una IA que busca oportunidades con enlaces y un filtro que solo deja pasar las que merecen una prueba pequeña. Funciona en tu computadora, cuando tú quieras.

```mermaid
flowchart LR
  A[🧠 Cuánto dinero tengo] --> B[⚙️ Cálculo del rendimiento al esperar]
  B --> C[🤖 Búsqueda con enlaces]
  C --> D[🤖 IA que cuestiona]
  D --> E[⚙️ Filtro]
  E -->|no pasó| C
  E -->|pasó| F[🧠 Prueba pequeña]
```

## 2. Antes de empezar

- Python 3.9 o posterior. Probado con Python 3.12 en Ubuntu 24.04 el 23/12/2026.
- Claude Code o Codex, con la suscripción que ya tienes. La búsqueda consume parte de la cuota de tu plan. El resto no consume nada.
- Node, opcional, para una de las pruebas.

## 3. El árbol final

```
radar-de-oportunidades/
├── kit/index.html, conta.js     la página en el navegador
├── kit/filtro.js                el filtro dentro de la página
├── kit/pedido.js                el texto de la solicitud (fuente única)
├── radar/conta.py               el rendimiento al esperar y el mínimo que debe rendir el negocio
├── radar/filtro.py              los veredictos
├── radar/__main__.py            los comandos
├── .claude/skills/varredura/    las instrucciones que sigue la IA
├── exemplos/padarias/           una búsqueda real
└── tests/test_radar.py          16 pruebas
```

## 4. Pasos

### Paso 1 — Carpeta y repositorio (🧠 tú)

```bash
mkdir radar-de-oportunidades && cd radar-de-oportunidades && git init -b main
mkdir -p radar kit tests exemplos .claude/skills/varredura
```

Verifica que `ls -A` muestre `.claude .git exemplos kit radar tests`.

### Paso 2 — El cálculo (🤖 Claude Code o Codex)

Pídele a la IA lo siguiente.

> Crea `radar/conta.py` usando solo la biblioteca estándar. La función `espera(capital, taxa, ir, inflacao)` calcula el rendimiento anual bruto, después de impuestos y en términos de poder adquisitivo, además de cuántos años tarda el capital en duplicarse (`None` si no se duplica). La función `negocio(investimento, lucro_mes, trabalho_mes, rampa, premio, revenda, taxa, ir)` calcula el mínimo mensual, si el negocio compensa la espera (alcanza el mínimo e iguala el rendimiento del dinero inmovilizado en un máximo de 10 años), cuántos meses tarda en recuperarse la inversión y cuántos meses tarda en igualar el rendimiento del dinero inmovilizado, con un límite de 360. Rechaza los números no válidos con `ValueError`. Escribe primero las pruebas.

El archivo listo es [`radar/conta.py`](radar/conta.py). Cuando tengas listo el comando del paso 5, ejecuta `python3 -m radar conta --capital 2000000` y verifica que la línea `Bruto` muestre `R$ 273.000 por ano`.

### Paso 3 — La solicitud de búsqueda (🧠 tú y 🤖 IA)

El texto está en [`kit/pedido.js`](kit/pedido.js), entre acentos graves, con los campos `{INTERESSE}`, `{CIDADE}`, `{CAPITAL}` y `{HORAS}`. Las cuatro rondas son señales, oportunidades candidatas, objeciones y prueba. Cambia el texto solo ahí, porque la página y el comando lo leen del mismo archivo.

### Paso 4 — El filtro (🤖 IA)

Pídele a la IA lo siguiente.

> Crea `radar/filtro.py`. Cada oportunidad es un diccionario con los campos de la solicitud. Aplica los veredictos en este orden. VOLTA PARA A PESQUISA (VOLVER A INVESTIGAR) si falta un campo o hay menos de 2 sitios diferentes, NÃO PAGA A ESPERA (NO COMPENSA LA ESPERA), NÃO CABE (NO ENCAJA), DIMINUA O TESTE (REDUCE EL ALCANCE DE LA PRUEBA) si supera el máximo permitido o los 90 días, y TESTE PEQUENO (PRUEBA PEQUEÑA). Indica siempre el motivo. El filtro debe indicar que no abre los enlaces.

El archivo listo es [`radar/filtro.py`](radar/filtro.py).

### Paso 5 — Los comandos y las pruebas (🤖 IA)

Los archivos listos son [`radar/__main__.py`](radar/__main__.py) y [`tests/test_radar.py`](tests/test_radar.py). El archivo `radar/__init__.py` puede quedar vacío.

Ejecuta `python3 -m unittest discover -s tests` y verifica que aparezcan `Ran 16 tests` y `OK`.

### Paso 6 — La página (🤖 IA)

La calculadora de [`kit/index.html`](kit/index.html) usa [`kit/conta.js`](kit/conta.js), que hace el mismo cálculo en JavaScript. La calculadora, los comandos y los ejemplos muestran los resultados en portugués. [`kit/filtro.js`](kit/filtro.js) aplica el mismo filtro. Dos pruebas comparan la página con el programa. Abre `kit/index.html` en el navegador, ingresa `2.000.000` y verifica que aparezca `R$ 273.000 por ano`.

### Paso 7 — La skill (🧠 tú)

Guarda [`.claude/skills/varredura/SKILL.md`](.claude/skills/varredura/SKILL.md). La skill le indica a la IA que haga el cálculo, siga la solicitud, guarde `oportunidades.json` y muestre el resultado del filtro sin cambiar los números.

### Paso 8 — La primera búsqueda (🤖 IA y 🧠 tú)

```bash
claude "Use a skill varredura"
python3 -m radar filtro oportunidades.json --capital 200000
```

Verifica que cada oportunidad candidata tenga un veredicto y un motivo. El ejemplo real está en [`exemplos/padarias/`](exemplos/padarias/).

## 5. Programación

Puedes tomártelo con calma y repetir la búsqueda cuando cambie la tasa o te interese explorar otro tema. Si quieres un recordatorio mensual, agrégalo a tu calendario.

## 6. Cuando algo salga mal

| Qué pasa | Qué hacer |
|---|---|
| Todas las oportunidades reciben VOLTA PARA A PESQUISA | Si la IA usó dos enlaces del mismo sitio, pídele otra fuente. |
| Todo pasa el filtro | Revisa las estimaciones. Pide el cálculo de cada cifra y prueba con una ganancia 30% menor. |
| El filtro dice que el archivo es incorrecto | Pídele a la IA el JSON puro, sin texto antes ni después. |

## 7. Próximos pasos

- Ajusta el límite de la prueba (`--teto-teste`) y la prima por riesgo (`--premio`) a tus propios valores.
- ¿Ya tienes una empresa con datos de ventas? Usa [INEMA Business Discovery](https://github.com/inematds/inema-business-discovery).