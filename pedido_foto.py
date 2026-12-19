#!/usr/bin/env python3
"""pedido_foto.py — monta o pedido de edição pontual de foto: muda SÓ o que você apontou, o resto fica.

Serve para qualquer IA de imagem que aceita pedido em texto (Gemini/Nano Banana, Canva e outras).
Não chama nenhuma IA, não precisa de internet: só escreve o pedido certo para você colar.

Exemplos:
  python3 pedido_foto.py --alvo "o casaco azul de bolinhas" --muda "estampa de vaquinha"
  python3 pedido_foto.py --alvo "a faixa do cartaz" --cor "#facc15"
  python3 pedido_foto.py --alvo "o título do cartaz" --fonte "Montserrat"
  python3 pedido_foto.py --alvo "o pote de doce" --recorte
  python3 pedido_foto.py --conferir          # a lista para conferir o resultado

Saída: o pedido em texto (código 0). Erro de entrada: mensagem no stderr (código 2).
"""
import argparse
import re
import sys

MANTER_PADRAO = ["a pessoa e o rosto", "a pose", "a luz e as sombras", "o fundo", "as cores do resto da imagem"]

CONFERIR = [
    "Ponha a foto antiga e a nova lado a lado.",
    "O rosto é o mesmo? (olhos, boca, cabelo)",
    "A pose e o enquadramento são os mesmos?",
    "O fundo ficou igual?",
    "Só o que você apontou mudou? Procure mudanças em volta dele (mãos, bordas, sombra).",
    "Pediu cor por código? Confira com o conta-gotas de um editor: o código tem de bater.",
    "Pediu uma fonte? A letra é a do nome pedido, com o texto escrito certo, letra por letra?",
    "Pediu recorte? Olhe a borda com zoom: cabelo, dedo e alça não podem ter sumido.",
    "Algo a mais mudou? Não repita o pedido inteiro: aponte só o erro, num pedido curto.",
]

HEX = re.compile(r"^#?([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")


def normaliza_cor(cor):
    """'#fc1' ou 'FACC15' -> '#FFCC11' / '#FACC15'. Código inválido -> ValueError."""
    m = HEX.match(cor.strip())
    if not m:
        raise ValueError(f"código de cor inválido: {cor!r} (use #RRGGBB, ex.: #FACC15)")
    h = m.group(1)
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return "#" + h.upper()


def montar(alvo, muda=None, cor=None, fonte=None, recorte=False, manter=None):
    """Devolve o pedido em texto. Exige o alvo e pelo menos uma mudança."""
    alvo = (alvo or "").strip()
    if not alvo:
        raise ValueError("diga o que mudar: --alvo \"o casaco azul\"")
    if not (muda or cor or fonte or recorte):
        raise ValueError("diga a mudança: --muda, --cor, --fonte ou --recorte")
    acoes = []
    if muda:
        acoes.append(f"troque por: {muda.strip()}")
    if cor:
        acoes.append(f"pinte com a cor exata {normaliza_cor(cor)} (código hexadecimal)")
    if fonte:
        acoes.append(f"use a fonte {fonte.strip()}, sem mudar o texto escrito")
    if recorte:
        acoes.append("recorte só esse objeto e tire todo o fundo (fundo transparente)")
    fica = [m.strip() for m in (manter or MANTER_PADRAO) if m.strip()]
    linhas = [
        f"Nesta imagem, mexa só neste pedaço: {alvo}.",
        "O que fazer: " + "; ".join(acoes) + ".",
        "Não mude mais nada. Mantenha igual: " + ", ".join(fica) + ".",
        "Não gere uma imagem nova do zero: edite esta.",
    ]
    return "\n".join(linhas)


def main(argv=None):
    p = argparse.ArgumentParser(description="Pedido de edição pontual: muda só o que você apontou.")
    p.add_argument("--alvo", help="o pedaço da foto que muda (ex.: 'o casaco azul')")
    p.add_argument("--muda", help="no que ele vira (ex.: 'estampa de vaquinha')")
    p.add_argument("--cor", help="código da cor da sua marca (ex.: #FACC15)")
    p.add_argument("--fonte", help="nome da fonte (ex.: Montserrat)")
    p.add_argument("--recorte", action="store_true", help="recortar o objeto e tirar o fundo")
    p.add_argument("--manter", action="append", help="o que tem de ficar igual (repita a opção)")
    p.add_argument("--conferir", action="store_true", help="mostra a lista para conferir o resultado")
    a = p.parse_args(argv)
    if a.conferir:
        print("\n".join(f"{i}. {t}" for i, t in enumerate(CONFERIR, 1)))
        return 0
    try:
        print(montar(a.alvo, a.muda, a.cor, a.fonte, a.recorte, a.manter))
    except ValueError as e:
        print(f"erro: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
