# Change Just One Detail in Your Photo

[![Change just the detail](guia/assets/banner-en.jpg)](https://inematds.github.io/foto-muda-so-o-detalhe/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Video: https://youtube.com/shorts/Z3P2-ZIW_P8

## What it is

You ask AI to change the color of a shirt and get back a different person, with a different face and a different background. This free kit is for anyone who creates graphics for a small business or their own social media without a design background. It includes ready-to-use prompts that tell an AI image tool exactly what to change and what to keep the same. You can specify the garment to edit, the exact brand color by its code, the typeface by name, or the product to cut out from its background. The kit also includes a checklist for reviewing the result. All you need is an AI image tool that accepts text prompts. The prompt builder is optional and runs on your computer.

## 📖 User guide

Full guide (landing page and step-by-step instructions, no technical knowledge required): **https://inematds.github.io/foto-muda-so-o-detalhe/guia/en/**  
(in progress).

- Ready-to-copy prompts: [PROMPTS.md](PROMPTS.md)
- Checklist for reviewing the edited photo: [CHECKLIST.md](CHECKLIST.md)

## Getting started without coding

Open Claude Code or Codex in a folder of your choice and paste this:

```text
Read the repository at https://github.com/inematds/foto-muda-so-o-detalhe (the README, PROMPTS.md, and CHECKLIST.md). Explain in plain language how to ask an AI image tool to change just one part of my photo while keeping everything else the same. Then help me write the prompt for my photo: ask what I want to change and what needs to stay the same. Ask for my approval before installing anything.
```

## What it doesn't do

- Your AI image tool edits the photo. The kit writes the prompt and shows you how to review the result.
- Results can vary. A targeted edit can still change a hand, an edge, or a shadow by accident. Use the checklist to catch those changes.
- Results haven't been measured in any specific image tool. The kit's tests cover the prompt builder.
- Each image tool's usage limits depend on its plan.
- Canva is still a good place to put together the entire design. The kit works alongside your image editor.

## How much it costs

The guide and the kit are free, and the kit doesn't charge for use. You only need an image AI tool, which can be the one you already use. Usage limits and billing depend on its plan: check the price on the official website.

- **🧠 AI:** The image AI tool you choose edits the photo and makes the fixes. Each attempt counts toward its plan's usage limit.
- **⚙️ Software, no AI:** The prompt builder (optional) writes the prompt and shows the checklist on your computer, with no internet and no AI usage.

## What’s in the kit

This kit helps you ask the AI to change just one part of a photo, say what should stay the same, and check whether it followed your instructions. Here’s what you get:

**The essentials**

- **[Prompt to change one garment (in Portuguese)](PROMPTS.md)**: asks the AI to change one garment and keep the face, pose, lighting, and background the same.
- **[Poster prompts for color and lettering (in Portuguese)](PROMPTS.md)**: ask the AI to match your exact brand color using its color code or switch to a font by name while keeping the wording the same.
- **[Prompt to remove the background (in Portuguese)](PROMPTS.md)**: asks the AI to show only the product on a transparent background and keep its shape, color, and label the same.
- **[Prompt to fix an unintended change (in Portuguese)](PROMPTS.md)**: points out just the part that changed and asks the AI to restore it to how it looked in the original photo.
- **[Checklist for the edited photo (in Portuguese)](CHECKLIST.md)**: walks you through nine checks as you compare the original and edited photos side by side, including the face, pose, background, edges, color, and lettering.
- **[Prompt builder (optional)](pedido_foto.py)**: writes a prompt that says which part to edit, what to change, and what to keep the same, so you can paste it into your AI image tool. It requires Python.

**Also included**

- **[Guide to building your own kit (in Portuguese)](PLAYBOOK.md)**: shows you how to build this kit from scratch with an AI coding tool, with step-by-step instructions, prompts, and a final check.
- **[Prompt builder tests](tests/test_pedido_foto.py)**: use seven test cases to check that the prompt builder writes the right prompt and rejects invalid color codes. The tests cover the prompt builder itself.

---

## Technical installation

### Prerequisites

- Python 3.8+ (standard library only, no dependencies). Tested on Linux with Python 3.12 on December 19, 2026.

### Download

```bash
git clone https://github.com/inematds/foto-muda-so-o-detalhe.git
cd foto-muda-so-o-detalhe
```

### Build a prompt

```bash
python3 pedido_foto.py --alvo "o casaco azul de bolinhas" --muda "estampa de vaquinha"
python3 pedido_foto.py --alvo "a faixa do cartaz" --cor "#facc15"
python3 pedido_foto.py --alvo "o título do cartaz" --fonte "Montserrat"
python3 pedido_foto.py --alvo "o pote de doce" --recorte
python3 pedido_foto.py --alvo "a blusa" --muda "vermelha" --manter "o colar" --manter "o sorriso"
python3 pedido_foto.py --conferir      # a lista do CHECKLIST.md
```

Actual output from the first example:

```text
Nesta imagem, mexa só neste pedaço: o casaco azul de bolinhas.
O que fazer: troque por: estampa de vaquinha.
Não mude mais nada. Mantenha igual: a pessoa e o rosto, a pose, a luz e as sombras, o fundo, as cores do resto da imagem.
Não gere uma imagem nova do zero: edite esta.
```

| Situation | Exit code |
|---|---|
| Prompt generated (or `--conferir` used) | 0 |
| Missing `--alvo`, missing edit, or invalid color code (e.g., `verde`, `#12345`) | 2 |

The color accepts `#RGB` or `#RRGGBB`, with or without the `#`, and is always returned as uppercase `#RRGGBB`.

### In your code

```python
from pedido_foto import montar, normaliza_cor
texto = montar("a faixa", cor="#facc15", manter=["o texto", "o fundo"])
```

### Tests

```bash
python3 -m unittest discover tests
```

Seven cases in `tests/test_pedido_foto.py` cover a simple edit with the default list of things to keep, color normalization (`facc15` → `#FACC15`, `#fc1` → `#FFCC11`), an invalid color, a font change combined with a cutout, a custom list of things to keep, a missing target or edit, and command-line exit codes.

### Files

| File | Purpose |
|---|---|
| `pedido_foto.py` | Builds prompts (command line and `montar` function) |
| `PROMPTS.md` | 5 ready-to-copy prompts |
| `CHECKLIST.md` | 9 checks for reviewing the edited photo |
| `tests/test_pedido_foto.py` | The 7 tests |

## The process from start to finish

Who does what: 🧠 you in a session with the AI · ⚙️ script · 🤖 `claude -p` (unused in this kit).

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Ask the AI to read and explain the kit | Paste the prompt from “Getting started without coding” | 🧠 |
| 2 | Choose which part of the photo to edit and what to change | Read `PROMPTS.md` | 🧠 |
| 3 | Build a prompt (or copy a ready-made one) | `python3 pedido_foto.py --alvo "…" --muda "…"` | ⚙️ |
| 4 | Paste the prompt and attach the photo in your AI image tool. Select the area to edit if the tool supports it. | — | 🧠 |
| 5 | Compare the edited photo with the original side by side | `CHECKLIST.md` / `python3 pedido_foto.py --conferir` | 🧠 |
| 6 | Did anything else change? Ask for a fix to just that detail. | Prompt 5 in `PROMPTS.md` | 🧠 |
| 7 | (Maintenance) Run the tests after changing the program | `python3 -m unittest discover tests` | ⚙️ |

**INEMA.CLUB** · https://inema.club