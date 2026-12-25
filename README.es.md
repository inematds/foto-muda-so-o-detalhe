# Cambia solo un detalle de la foto

[![Cambia solo el detalle](guia/assets/banner-es.jpg)](https://inematds.github.io/foto-muda-so-o-detalhe/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Vídeo: https://youtube.com/shorts/Z3P2-ZIW_P8

## Qué es

Le pides a la IA que cambie el color de una blusa y te devuelve otra persona, con otro rostro y otro fondo. Este kit gratuito
es para quienes crean contenido visual para un pequeño negocio o para sus propias redes sin dedicarse al diseño. Incluye
instrucciones listas para copiar que le dicen a la IA de imágenes qué cambiar y qué conservar, o le indican el color exacto
de la marca mediante su código, la tipografía por su nombre o cómo dejar el producto sin fondo. También incluye una lista
para revisar el resultado. Solo necesitas una IA de imágenes que acepte instrucciones escritas. El programa que prepara
las instrucciones es opcional y se ejecuta en tu computadora.

## 📖 Guía de uso

Guía completa con página de inicio y pasos sencillos, sin tecnicismos: **https://inematds.github.io/foto-muda-so-o-detalhe/guia/es/**
(en preparación).

- Instrucciones listas para copiar: [PROMPTS.md](PROMPTS.md)
- Lista para revisar la foto nueva: [CHECKLIST.md](CHECKLIST.md)

## Para empezar sin programar

Abre Claude Code o Codex en una carpeta tuya y pega este texto:

```text
Lee el repositorio https://github.com/inematds/foto-muda-so-o-detalhe (el README, PROMPTS.md y CHECKLIST.md). Explícame en palabras sencillas cómo pedirle a una IA de imágenes que cambie solo una parte de mi foto sin tocar el resto. Luego ayúdame a preparar las instrucciones para mi foto: pregúntame qué quiero cambiar y qué debe quedar igual. No instales nada sin mi permiso.
```

## Qué no hace

- La edición corre a cargo de la IA de imágenes que uses. El kit prepara las instrucciones y te enseña a revisar el resultado.
- El resultado puede variar. A veces, al editar un detalle, la IA también cambia una mano, un borde o una sombra. La lista de verificación te ayuda a detectar esos cambios.
- El kit no se ha evaluado con ninguna herramienta de imágenes específica. Sus pruebas verifican el programa que prepara las instrucciones.
- El límite de uso de cada herramienta de imágenes depende de su plan.
- El kit complementa los editores de imágenes. Canva sigue siendo una buena opción para montar el diseño completo.

## Cuánto cuesta

La guía y el kit son gratis, y el kit no cobra por uso. Solo necesitas una IA de imágenes, que puede ser la que ya usas. El límite de uso y el cobro dependen de su plan: revisa el precio en el sitio oficial.

- **🧠 IA:** La IA de imágenes que elijas edita la foto y hace las correcciones. Cada intento cuenta en el límite de su plan.
- **⚙️ Programa, sin IA:** El generador de instrucciones (opcional) escribe el texto y muestra la lista de verificación en tu computadora, sin internet y sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a pedirle a la IA que cambie solo una parte de la foto, indicarle qué debe quedar igual y revisar si el resultado coincide con lo que pediste. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Instrucción para cambiar la ropa (en portugués)](PROMPTS.md)**: pide cambiar una prenda y mantener el rostro, la pose, la luz y el fondo.
- **[Instrucciones para el cartel: color y tipografía (en portugués)](PROMPTS.md)**: piden aplicar el color exacto de tu marca indicando su código o cambiar la tipografía indicando el nombre de la fuente, sin modificar el texto.
- **[Instrucción para quitar el fondo (en portugués)](PROMPTS.md)**: pide dejar solo el producto sobre un fondo transparente y mantener su forma, su color y su etiqueta.
- **[Instrucción para corregir un detalle (en portugués)](PROMPTS.md)**: señala solo el detalle que quedó distinto en la foto nueva y pide dejarlo como estaba en la original.
- **[Lista de verificación de la foto nueva (en portugués)](CHECKLIST.md)**: te guía en nueve pasos para comparar la foto original con la nueva y revisar el rostro, la pose, el fondo, los bordes, el color y la tipografía.
- **[Generador de instrucciones (opcional)](pedido_foto.py)**: escribe una instrucción que indica qué parte de la foto quieres editar, qué debe cambiar y qué debe quedar igual, para que la pegues en la IA. Requiere Python.

**Qué más incluye**

- **[Manual para crear tu propio kit (en portugués)](PLAYBOOK.md)**: te muestra cómo recrear este kit desde cero con una IA de programación, con pasos, instrucciones y una revisión final.
- **[Pruebas del generador de instrucciones](tests/test_pedido_foto.py)**: comprueban en siete casos que el generador escriba la instrucción adecuada y rechace los códigos de color inválidos. No ponen a prueba la IA.

---

## Instalación técnica

### Requisitos previos

- Python 3.8+ (solo la biblioteca estándar, sin dependencias externas). Probado en Linux con Python 3.12 el 19/12/2026.

### Descargar

```bash
git clone https://github.com/inematds/foto-muda-so-o-detalhe.git
cd foto-muda-so-o-detalhe
```

### Preparar las instrucciones

```bash
python3 pedido_foto.py --alvo "o casaco azul de bolinhas" --muda "estampa de vaquinha"
python3 pedido_foto.py --alvo "a faixa do cartaz" --cor "#facc15"
python3 pedido_foto.py --alvo "o título do cartaz" --fonte "Montserrat"
python3 pedido_foto.py --alvo "o pote de doce" --recorte
python3 pedido_foto.py --alvo "a blusa" --muda "vermelha" --manter "o colar" --manter "o sorriso"
python3 pedido_foto.py --conferir      # a lista do CHECKLIST.md
```

El primer ejemplo genera esta salida:

```text
Nesta imagem, mexa só neste pedaço: o casaco azul de bolinhas.
O que fazer: troque por: estampa de vaquinha.
Não mude mais nada. Mantenha igual: a pessoa e o rosto, a pose, a luz e as sombras, o fundo, as cores do resto da imagem.
Não gere uma imagem nova do zero: edite esta.
```

| Situación | Código de salida |
|---|---|
| Se generaron las instrucciones o se usó `--conferir` | 0 |
| Falta `--alvo`, falta indicar el cambio o el código de color no es válido (p. ej., `verde`, `#12345`) | 2 |

El programa acepta colores en formato `#RGB` o `#RRGGBB`, con o sin `#`, y siempre los devuelve como `#RRGGBB` en mayúsculas.

### En tu código

```python
from pedido_foto import montar, normaliza_cor
texto = montar("a faixa", cor="#facc15", manter=["o texto", "o fundo"])
```

### Pruebas

```bash
python3 -m unittest discover tests
```

Los 7 casos de `tests/test_pedido_foto.py` cubren un cambio sencillo con la lista predeterminada de elementos que deben
quedar igual, la normalización del color (`facc15` → `#FACC15`, `#fc1` → `#FFCC11`), un color no válido, el uso de una
tipografía junto con el recorte, una lista personalizada de elementos que se deben conservar, la falta de un elemento
que editar o de un cambio, y los códigos de salida del terminal.

### Archivos

| Archivo | Para qué sirve |
|---|---|
| `pedido_foto.py` | Prepara las instrucciones desde el terminal o con la función `montar` |
| `PROMPTS.md` | 5 instrucciones listas para copiar |
| `CHECKLIST.md` | 9 comprobaciones para revisar la foto nueva |
| `tests/test_pedido_foto.py` | Las 7 pruebas |

## El proceso, de principio a fin

🧠 Tú en una sesión con la IA · ⚙️ Script · 🤖 `claude -p` (este kit no lo usa).

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Pedirle a la IA que lea el kit y lo explique | Pegar el texto de «Para empezar sin programar» | 🧠 |
| 2 | Elegir qué parte de la foto editar y qué cambiar | Leer `PROMPTS.md` | 🧠 |
| 3 | Preparar las instrucciones o copiar unas ya listas | `python3 pedido_foto.py --alvo "…" --muda "…"` | ⚙️ |
| 4 | Pegar las instrucciones y adjuntar la foto en tu IA de imágenes. Marca la parte que quieres editar si la herramienta lo permite | — | 🧠 |
| 5 | Comparar la foto nueva con la original, una al lado de la otra | `CHECKLIST.md` / `python3 pedido_foto.py --conferir` | 🧠 |
| 6 | Si cambió algo más, pedir que corrija solo ese detalle | Instrucción 5 de `PROMPTS.md` | 🧠 |
| 7 | (Mantenimiento) Ejecutar las pruebas después de modificar el programa | `python3 -m unittest discover tests` | ⚙️ |

**INEMA.CLUB** · https://inema.club