# Muda só o detalhe da foto

[![Muda só o detalhe](guia/assets/banner.jpg)](https://inematds.github.io/foto-muda-so-o-detalhe/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

🎬 Vídeo: https://youtube.com/shorts/Z3P2-ZIW_P8

## O que é

Você pede para a IA trocar a cor de uma blusa e recebe outra pessoa, com outro rosto e outro fundo. Este kit grátis
é para quem cuida da arte de um pequeno negócio ou das próprias redes, sem ser designer: ele traz pedidos prontos
que dizem à IA de imagem o que mudar e tudo o que tem de ficar igual (a roupa, a cor exata da marca pelo código,
a letra pelo nome da fonte, o produto sem fundo), mais um checklist para conferir o resultado. Você só precisa de
uma IA de imagem que aceite pedido em texto; o programa que monta o pedido é opcional e roda no seu computador.

## 📖 Guia de uso

Guia completo (landing + passo a passo, sem nada técnico): **https://inematds.github.io/foto-muda-so-o-detalhe/guia/**
(em montagem).

- Pedidos prontos para copiar: [PROMPTS.md](PROMPTS.md)
- Checklist para conferir a foto nova: [CHECKLIST.md](CHECKLIST.md)

## Para começar sem programar

Abra o Claude Code ou o Codex numa pasta sua e cole:

```text
Leia o repositório https://github.com/inematds/foto-muda-so-o-detalhe (o README, o PROMPTS.md e o CHECKLIST.md). Me explique em linguagem simples como pedir para uma IA de imagem mudar só um pedaço da minha foto sem mexer no resto. Depois me ajude a montar o pedido para a minha foto: pergunte o que eu quero mudar e o que tem de ficar igual. Não instale nada sem o meu sim.
```

## O que ele não faz

- Não edita a foto: quem edita é a IA de imagem que você usa. O kit escreve o pedido e ensina a conferir.
- Não garante o resultado. A edição pontual ainda erra às vezes (muda uma mão, uma borda, uma sombra); por isso o checklist.
- Não foi medido em nenhuma ferramenta específica: os testes do kit conferem o programa que monta o pedido, não a IA.
- O limite de uso de cada ferramenta de imagem depende do plano dela.
- O Canva continua sendo um bom lugar para montar a arte inteira; o kit não substitui editor nenhum.

## Quanto custa

O guia e o kit são gratuitos, e o kit não cobra por uso. Você só precisa de uma IA de imagem, que pode ser a que já usa. O limite de uso e a cobrança dependem do plano dela: confira o preço no site oficial.

- **🧠 IA:** A IA de imagem que você escolher edita a foto e faz os consertos. Cada tentativa conta no limite do plano dela.
- **⚙️ Programa, sem IA:** O montador de pedidos (opcional) escreve o texto e mostra o checklist no seu computador, sem internet e sem gastar IA.

## O que vem no kit

Este kit serve para você pedir à IA que mude só um pedaço da foto, dizendo também o que tem de ficar igual, e conferir se ela obedeceu. Para isso, você recebe:

**As peças principais**

- **[Pedido para trocar a roupa](PROMPTS.md)**: pede a troca de uma peça de roupa e manda manter o rosto, a pose, a luz e o fundo.
- **[Pedidos para cartaz: cor e letra](PROMPTS.md)**: pedem a cor da sua marca pelo código dela, ou a letra pelo nome da fonte, sem mudar o texto escrito.
- **[Pedido para tirar o fundo](PROMPTS.md)**: pede só o produto, com fundo transparente, e manda manter a forma, a cor e o rótulo.
- **[Pedido de conserto](PROMPTS.md)**: aponta só o que saiu diferente da foto original e pede para voltar aquele ponto como era.
- **[Checklist da foto nova](CHECKLIST.md)**: guia nove passos para comparar a foto antiga com a nova: rosto, pose, fundo, bordas, cor e letra.
- **[Montador de pedidos (opcional)](pedido_foto.py)**: escreve o pedido com o pedaço, a mudança e o que fica igual, para você colar na IA. Precisa de Python.

**O que vem junto**

- **[Manual para construir o seu](PLAYBOOK.md)**: mostra como refazer este kit do zero com uma IA de programação, com passos, pedidos e conferência final.
- **[Testes do montador](tests/test_pedido_foto.py)**: conferem em sete casos se o montador escreve o pedido certo e recusa código de cor inválido. Não testam a IA.

---

## Instalação técnica

### Pré-requisitos

- Python 3.8+ (só a biblioteca padrão; nenhuma dependência). Testado em Linux com Python 3.12, em 19/12/2026.

### Baixar

```bash
git clone https://github.com/inematds/foto-muda-so-o-detalhe.git
cd foto-muda-so-o-detalhe
```

### Montar um pedido

```bash
python3 pedido_foto.py --alvo "o casaco azul de bolinhas" --muda "estampa de vaquinha"
python3 pedido_foto.py --alvo "a faixa do cartaz" --cor "#facc15"
python3 pedido_foto.py --alvo "o título do cartaz" --fonte "Montserrat"
python3 pedido_foto.py --alvo "o pote de doce" --recorte
python3 pedido_foto.py --alvo "a blusa" --muda "vermelha" --manter "o colar" --manter "o sorriso"
python3 pedido_foto.py --conferir      # a lista do CHECKLIST.md
```

Saída de verdade do primeiro exemplo:

```text
Nesta imagem, mexa só neste pedaço: o casaco azul de bolinhas.
O que fazer: troque por: estampa de vaquinha.
Não mude mais nada. Mantenha igual: a pessoa e o rosto, a pose, a luz e as sombras, o fundo, as cores do resto da imagem.
Não gere uma imagem nova do zero: edite esta.
```

| Situação | Código de saída |
|---|---|
| pedido montado (ou `--conferir`) | 0 |
| falta `--alvo`, falta a mudança, ou código de cor inválido (ex.: `verde`, `#12345`) | 2 |

A cor aceita `#RGB` ou `#RRGGBB`, com ou sem `#`, e sai sempre como `#RRGGBB` em maiúsculas.

### No seu código

```python
from pedido_foto import montar, normaliza_cor
texto = montar("a faixa", cor="#facc15", manter=["o texto", "o fundo"])
```

### Testes

```bash
python3 -m unittest discover tests
```

7 casos em `tests/test_pedido_foto.py`: troca simples com o "mantenha igual" padrão, cor normalizada (`facc15` →
`#FACC15`, `#fc1` → `#FFCC11`), cor inválida, fonte + recorte, lista de "manter" própria, falta de alvo ou de
mudança, e os códigos de saída do terminal.

### Arquivos

| Arquivo | O que é |
|---|---|
| `pedido_foto.py` | monta o pedido (terminal + função `montar`) |
| `PROMPTS.md` | 5 pedidos prontos para copiar |
| `CHECKLIST.md` | 9 conferências da foto nova |
| `tests/test_pedido_foto.py` | os 7 testes |

## O processo, do início ao fim

Quem faz: 🧠 você numa sessão com a IA · ⚙️ script · 🤖 `claude -p` (não usado neste kit).

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Pedir à IA que leia o kit e explique | colar o pedido de "Para começar sem programar" | 🧠 |
| 2 | Escolher o pedaço da foto e o que muda | ler `PROMPTS.md` | 🧠 |
| 3 | Montar o pedido (ou copiar um pronto) | `python3 pedido_foto.py --alvo "…" --muda "…"` | ⚙️ |
| 4 | Colar o pedido com a foto na sua IA de imagem (marque o pedaço, se ela deixar) | — | 🧠 |
| 5 | Conferir a foto nova lado a lado com a antiga | `CHECKLIST.md` / `python3 pedido_foto.py --conferir` | 🧠 |
| 6 | Mudou algo a mais? Pedir só o conserto daquele ponto | pedido 5 do `PROMPTS.md` | 🧠 |
| 7 | (manutenção) Rodar os testes depois de mexer no programa | `python3 -m unittest discover tests` | ⚙️ |

**INEMA.CLUB** · https://inema.club
