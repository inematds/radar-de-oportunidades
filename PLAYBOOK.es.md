# Playbook: del dinero inmovilizado a la primera prueba, desde una carpeta vacía

## 1. Lo que vas a construir

Un radar personal: una calculadora que te dice cuánto tiene que rendir un negocio, una IA que busca oportunidades y aporta enlaces, y un filtro que solo deja pasar las que merecen una prueba pequeña. Funciona en tu computadora cuando quieras.

```mermaid
flowchart LR
  A[🧠 Cuánto dinero tengo] --> B[⚙️ Cálculo del rendimiento al esperar]
  B --> C[🤖 Búsqueda con enlaces]
  C --> D[🤖 IA que cuestiona las propuestas]
  D --> E[⚙️ Filtro]
  E -->|no pasó| C
  E -->|pasó| F[🧠 Prueba pequeña]
```

## 2. Antes de empezar

- Python 3.9 o posterior. Probado con Python 3.12, Ubuntu 24.04, el 23/12/2026.
- Claude Code o Codex, con la suscripción que ya tienes. La búsqueda consume parte de la cuota del plan. El resto no consume cuota.
- Node, opcional, para una de las pruebas.

## 3. El árbol final

```
radar-de-oportunidades/
├── kit/index.html, conta.js     la calculadora en el navegador
├── kit/pedido.js                el texto de la solicitud (fuente única)
├── radar/conta.py               el cálculo del rendimiento al esperar y el umbral del negocio
├── radar/filtro.py              los veredictos
├── radar/__main__.py            los comandos
├── .claude/skills/varredura/    las instrucciones que sigue la IA
├── exemplos/padarias/           una búsqueda real
└── tests/test_radar.py          13 pruebas
```

## 4. Pasos

### Paso 1 — Carpeta y repositorio (🧠 tú)
```bash
mkdir radar-de-oportunidades && cd radar-de-oportunidades && git init -b main
mkdir -p radar kit tests exemplos .claude/skills/varredura
```
Para verificarlo, ejecuta `ls -A` → `.claude .git exemplos kit radar tests`.

### Paso 2 — El cálculo (🤖 Claude Code o Codex)
Solicitud:
> Crea `radar/conta.py` usando solo la biblioteca estándar. Función `espera(capital, taxa, ir, inflacao)`: rendimiento bruto, después de impuestos y en términos de poder adquisitivo, por año, y en cuántos años se duplica el capital (`None` si no se duplica). Función `negocio(investimento, lucro_mes, trabalho_mes, rampa, premio, revenda, taxa, ir)`: mínimo mensual, meses para recuperar la inversión y meses para igualar el rendimiento del dinero inmovilizado, con un límite de 360 meses. Rechaza los números inválidos con `ValueError`. Escribe primero las pruebas.

Archivo terminado: [`radar/conta.py`](radar/conta.py). Cuando esté listo el comando del paso 5, verifica el resultado con `python3 -m radar conta --capital 2000000` → la línea `Bruto` muestra `R$ 273.000 por ano`.

### Paso 3 — La solicitud de búsqueda (🧠 tú y 🤖 IA)
El texto está en [`kit/pedido.js`](kit/pedido.js), entre acentos graves, con los campos `{INTERESSE}`, `{CIDADE}`, `{CAPITAL}` y `{HORAS}`. Las cuatro rondas son señales, candidatas, objeciones y prueba. Cambia el texto solo ahí, porque la página y el comando lo leen del mismo lugar.

### Paso 4 — El filtro (🤖 IA)
Solicitud:
> Crea `radar/filtro.py`. Cada oportunidad es un diccionario con los campos de la solicitud. Aplica los veredictos en este orden: VOLTA PARA A PESQUISA (VUELVE A INVESTIGAR, si falta un campo o hay menos de 2 sitios distintos), NÃO PAGA A ESPERA (NO SUPERA EL RENDIMIENTO DE ESPERAR), NÃO CABE (NO ENCAJA), DIMINUA O TESTE (REDUCE EL ALCANCE DE LA PRUEBA, si supera el tope o los 90 días), TESTE PEQUENO (PRUEBA PEQUEÑA). Indica siempre el motivo. El filtro debe indicar que no abre los enlaces.

Archivo terminado: [`radar/filtro.py`](radar/filtro.py).

### Paso 5 — Los comandos y las pruebas (🤖 IA)
Archivos terminados: [`radar/__main__.py`](radar/__main__.py) y [`tests/test_radar.py`](tests/test_radar.py). El archivo `radar/__init__.py` puede quedar vacío.
Para verificarlo, ejecuta `python3 -m unittest discover -s tests` → `Ran 13 tests` y `OK`.

### Paso 6 — La página (🤖 IA)
La calculadora en [`kit/index.html`](kit/index.html) usa [`kit/conta.js`](kit/conta.js), que implementa el mismo cálculo en JavaScript. La calculadora, los comandos y los ejemplos muestran sus resultados en portugués. Una de las pruebas compara las dos implementaciones. Para verificarlo, abre `kit/index.html` en el navegador y escribe `2.000.000` → `R$ 273.000 por ano`.

### Paso 7 — La skill (🧠 tú)
Guarda [`.claude/skills/varredura/SKILL.md`](.claude/skills/varredura/SKILL.md). Le indica a la IA que haga el cálculo, siga la solicitud, guarde `oportunidades.json` y muestre el resultado del filtro sin alterar los números.

### Paso 8 — La primera búsqueda (🤖 IA y 🧠 tú)
```bash
claude "Use a skill varredura"
python3 -m radar filtro oportunidades.json --capital 200000
```
Verifica que cada candidata salga con un veredicto y un motivo. El ejemplo real está en [`exemplos/padarias/`](exemplos/padarias/).

## 5. Programación

No hace falta programarla. Puedes ir con calma y repetir la búsqueda cuando cambie la tasa o cuando tengas un tema nuevo. Si quieres un recordatorio mensual, agrégalo a tu calendario.

## 6. Si algo sale mal

| Qué pasa | Qué hacer |
|---|---|
| Todas las oportunidades vuelven a la etapa de investigación | La IA usó dos enlaces del mismo sitio. Pídele otra fuente. |
| Todas las oportunidades pasan el filtro | Cuestiona las estimaciones. Pide el cálculo de cada valor y prueba con una ganancia 30% menor. |
| El filtro dice que el archivo es incorrecto | Pídele a la IA solo el JSON, sin texto antes ni después. |

## 7. Próximos pasos

- Ajusta el tope de la prueba (`--teto-teste`) y la prima de riesgo (`--premio`) a tus propios valores.
- ¿Ya tienes una empresa con datos de ventas? Usa [INEMA Business Discovery](https://github.com/inematds/inema-business-discovery).