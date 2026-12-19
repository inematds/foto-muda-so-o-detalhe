# PLAYBOOK — Muda só o detalhe, da pasta vazia ao kit com testes

Para quem quer construir este kit do zero (ou um parecido) com o Claude Code ou o Codex. Leva ~20 minutos.

## Diagrama

```text
você (o pedaço + a mudança + o que fica)
        │
        ▼
pedido_foto.py ── montar() ──► texto do pedido ──► IA de imagem (com a foto) ──► foto nova
        │                                                              │
        └── --conferir ──► CHECKLIST ◄──────── você compara lado a lado ┘
```

## Árvore de pastas

```text
foto-muda-so-o-detalhe/
├── pedido_foto.py          # monta o pedido (CLI + montar/normaliza_cor)
├── tests/test_pedido_foto.py
├── PROMPTS.md              # 5 pedidos prontos
├── CHECKLIST.md            # 9 conferências
├── README.md · README.en.md · README.es.md
└── guia/                   # página do guia (PT, en/, es/) no GitHub Pages
```

## Passo a passo

1. **Pasta e git.** `mkdir foto-muda-so-o-detalhe && cd foto-muda-so-o-detalhe && git init -b main`
2. **O montador.** Peça à IA:
   ```text
   Crie pedido_foto.py (só biblioteca padrão, Python 3.8+). Função montar(alvo, muda=None, cor=None, fonte=None,
   recorte=False, manter=None) que devolve um pedido em 4 linhas: "Nesta imagem, mexa só neste pedaço: <alvo>.",
   "O que fazer: …" (troca, cor exata #RRGGBB, fonte sem mudar o texto, recorte com fundo transparente),
   "Não mude mais nada. Mantenha igual: <lista>." e "Não gere uma imagem nova do zero: edite esta.".
   Exija alvo e pelo menos uma mudança (ValueError). normaliza_cor aceita #RGB/#RRGGBB com ou sem # e devolve
   #RRGGBB maiúsculo; inválido = ValueError. CLI com --alvo --muda --cor --fonte --recorte --manter (repetível)
   --conferir; erro de entrada sai com código 2.
   ```
3. **Os testes.** Peça 7 casos em `tests/test_pedido_foto.py` (unittest): troca simples, cor normalizada, cor
   inválida, fonte + recorte, manter próprio, falta de alvo/mudança, códigos de saída. Rode:
   `python3 -m unittest discover tests` → `OK`.
4. **Os textos.** `PROMPTS.md` (um pedido por situação, com `< >` no que a pessoa troca, mais o pedido de conserto)
   e `CHECKLIST.md` (rosto, pose, fundo, borda, cor com conta-gotas, letra por letra, pedir só o conserto).
5. **README** com "O que é", o pedido para colar na IA, "O que ele não faz", "Instalação técnica" e
   "O processo, do início ao fim".
6. **Guia** pela skill `projetos-landing-guia` (página para leigo, sem comandos), em PT/EN/ES.
7. **Publicar:** `gh repo create inematds/foto-muda-so-o-detalhe --public --source=. --push` e GitHub Pages por Actions.

## Conferir que funciona

```bash
python3 -m unittest discover tests                       # OK (7 testes)
python3 pedido_foto.py --alvo "a faixa" --cor "fc1"      # ... cor exata #FFCC11 ...
python3 pedido_foto.py --alvo "a faixa" --cor "amarelo"; echo $?   # erro, 2
```

Sem agendamento: o kit roda quando você precisa de um pedido.
