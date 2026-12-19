# Pedidos prontos — muda só o detalhe da foto

Copie, troque o que está entre `< >` e cole na sua IA de imagem junto com a foto. Se a ferramenta deixa
tocar ou marcar o pedaço da foto, marque antes de colar. Um pedido por vez: é mais fácil conferir.

## 1. Trocar a roupa sem trocar a pessoa

```text
Nesta imagem, mexa só neste pedaço: <a blusa azul>.
O que fazer: troque por: <uma blusa vermelha lisa>.
Não mude mais nada. Mantenha igual: a pessoa e o rosto, a pose, a luz e as sombras, o fundo, as cores do resto da imagem.
Não gere uma imagem nova do zero: edite esta.
```

## 2. A cor exata da sua marca

```text
Nesta imagem, mexa só neste pedaço: <a faixa do cartaz>.
O que fazer: pinte com a cor exata <#FACC15> (código hexadecimal).
Não mude mais nada. Mantenha igual: o texto, as outras cores, o fundo.
Não gere uma imagem nova do zero: edite esta.
```

## 3. A letra do cartaz pelo nome da fonte

```text
Nesta imagem, mexa só neste pedaço: <o título do cartaz>.
O que fazer: use a fonte <Montserrat>, sem mudar o texto escrito.
Não mude mais nada. Mantenha igual: o tamanho e a posição do título, as cores, o fundo.
Não gere uma imagem nova do zero: edite esta.
```

## 4. Só o produto, sem o fundo

```text
Nesta imagem, mexa só neste pedaço: <o pote de doce>.
O que fazer: recorte só esse objeto e tire todo o fundo (fundo transparente).
Não mude mais nada. Mantenha igual: a forma, a cor e o rótulo do produto.
Não gere uma imagem nova do zero: edite esta.
```

## 5. Consertar o que saiu errado

Use depois de conferir (`CHECKLIST.md`), quando algo a mais mudou:

```text
Na última imagem, só <a mão esquerda> ficou diferente da original. Volte só ela como era. Não mexa em mais nada.
```

Quer montar o seu sem copiar? `python3 pedido_foto.py --alvo "<o pedaço>" --muda "<no que vira>"`.
