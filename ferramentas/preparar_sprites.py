"""Prepara as imagens geradas por IA para o jogo.

Lê `img/sprites/` (originais, fora do git) e grava em `jogo/sprites/` as folhas prontas e o
`sprites.json` que o jogo carrega. Para cada imagem: remove o fundo de cor lisa, corta as sobras,
iguala o tamanho e (nos personagens) alinha os pés numa mesma linha.

Estrutura esperada (nomes sem acento, minúsculos):

  img/sprites/herois/<heroi>/<animacao>_<n>.png     ex.: herois/humano/correr_1.png
  img/sprites/inimigos/<inimigo>/<animacao>_<n>.png ex.: inimigos/brasa/andar_1.png
  img/sprites/chefes/<chefe>/<parte>.png            ex.: chefes/boitata/cabeca.png, gomo.png, rabo.png
  img/sprites/fundos/<fase>/<camada>.png            ex.: fundos/boitata/ceu.png, longe.png, perto.png, chao.png

Animações reconhecidas: parado, correr, pular, cair, espada, poder, dano, andar, voar.
`retrato.png` dos heróis vira `jogo/sprites/herois/<heroi>_retrato.png` (sem fundo, até 900 px de
altura), para a tela de escolha de herói. Arquivos com outros nomes são ignorados.

Folha com várias poses: `<animacao>_folha.png` (ex.: correr_folha.png) com as poses lado a lado
(ou em linhas), separadas por fundo livre. A ferramenta recorta cada pose, na ordem de leitura
(linha a linha, da esquerda para a direita), e mantém o tamanho relativo entre elas.
`poses_folha.png` aceita uma folha mista: a ordem das poses tem de ser a de ORDEM_POSES abaixo.
Aceita .png, .jpg, .jpeg e .webp. O fundo é detectado pela cor das bordas da imagem; se a
imagem já vier com transparência, ela é mantida.

Pixel art (PixelLab): se a pasta de um personagem tiver GIFs com nome de animação
(`parado.gif`, `correr.gif`, ...), ela entra no modo pixel: usa só os GIFs, não redimensiona, mantém
todos os quadros na mesma caixa e usa a mesma âncora (os pés do `parado`) em todas as animações,
para o boneco não tremer. No ajustes.json, `"quadros": [2, 3, 4]` escolhe quais quadros do GIF
entram (contando do 1) e `"altura"` muda a altura do boneco no jogo (padrão 62 px).

Ajustes finos (opcional): `img/sprites/ajustes.json`, por exemplo
  {"herois/humano/pular_1": {"escala": 0.9}, "herois/humano/espada_2": {"dx": -6}}
  escala: multiplica o tamanho do quadro; dx/dy: desloca o quadro (em pixels da folha).

Uso (na raiz do projeto): python ferramentas/preparar_sprites.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
ORIGEM = RAIZ / "img" / "sprites"
DESTINO = RAIZ / "jogo" / "sprites"
EXTS = {".png", ".jpg", ".jpeg", ".webp"}
ANIMS = ["parado", "correr", "pular", "cair", "espada", "poder", "dano", "morrer", "andar", "voar", "preparar", "investida",
         "empinar", "gas", "cansada", "dormir", "acordar", "morder",   # dormir/acordar/morder: mímico
         "surgir", "agarrar", "sumir",   # mão de sombra (2026-11-28)
         "coice",   # Mula sem cabeça (2026-12-12)
         "jato", "baixa",   # Nessie (2026-12-12)
         "arranhao", "dardos", "caldeirao", "pesadelo", "fraco",   # Fobétor (2026-11-28; o flutuar é o parado)
         "atirar", "tripla", "facada", "recarregar", "tonto"]   # Robin Hood (2026-12-02)
PIXEL_ALTURA = 62   # altura do boneco em pixel art no jogo (px da tela virtual)

# altura no jogo (px da tela virtual 960x540) e altura na folha (resolução guardada)
PERSONAGEM = {
    "herois": {"altura": 72, "atlas": 192},
    "inimigos": {"altura": 44, "atlas": 112},
}
ALTURA_ESPECIFICA = {"inimigos/vagalume": 34}
PARTES_LADO = {"cabeca": 256, "cabeca_ataque": 256, "gomo": 160, "rabo": 128, "corpo": 256, "faixa_corpo": 256, "rolo_tras": 260, "rolo_frente": 260}   # maior lado (sem pixel)
# peças do chefe em pixel art: maior lado em px da arte (o jogo amplia; mesmo estilo do resto)
PARTES_PIXEL = {"cabeca": 46, "cabeca_ataque": 46, "gomo": 26, "rabo": 26, "corpo": 200, "faixa_corpo": 124, "rolo_tras": 256, "rolo_frente": 256}
# Fundos em pixel art: cada pixel da arte vira 2x2 na tela virtual (FUNDO_PIXEL). Alturas na
# resolução da arte: céu 270 (tela 540), longe 180 (360), perto 210 (420), chão 128 (ladrilho 256).
FUNDO_PIXEL = 2
FUNDO_ALTURA = {"ceu": 270, "longe": 180, "perto": 210, "chao": 128,
                # peças das árvores-plataforma (tela = o dobro): tronco que se repete na vertical,
                # raiz da base e galho horizontal com o topo reto (onde se pisa)
                "arvore_tronco": 150, "arvore_raiz": 40, "arvore_galho": 14,
                # copa (pasto, 2026-11-20): só as folhas, o tronco do jogo entra por baixo
                "arvore_copa": 0,
                # árvore inteira numa imagem só (floresta do arqueiro, 2026-12-02): raiz, tronco e copa; os galhos à parte
                "arvore_inteira": 0,
                # campo aberto do pasto (2026-11-20): o campo pintado (piso) e a faixa preta da frente
                "capim": 80, "frente": 70,
                # prado pintado no estilo do fundo (2026-11-20): o chão do pasto, com perspectiva
                "prado": 120, "prado_vala": 120,   # prado_vala (2026-11-21): o mesmo prado com a vala pintada no meio
                # kit do pasto no estilo Magibot (2026-11-20): barranco que se repete, ponta do barranco,
                # silhuetas da frente (tela inteira) e objetos-plataforma (altura do objeto recortado)
                "bloco_chao": 100, "bloco_beirada": 100, "cipos": 270,
                "feno": 40, "feno_pilha": 75, "cerca": 45, "carroca": 70, "tronco_caido": 40, "pedra": 55,
                # beirada da vala do pasto de dia (2026-11-21): o jogo espelha para o outro lado
                "vala_beirada": 150,
                # sala secreta do pasto (2026-11-21): fundo da caverna verde, chão de musgo e cogumelo-mola
                "sala_fundo": 420, "sala_chao": 160, "sala_mola": 70,
                # caverna e sonho do Fobétor (2026-11-28): fogueira (altar da caverna), escada e livro
                # flutuantes (plataformas do sonho) e caldeirão de veneno (perigo no chão)
                "fogueira": 60, "escada": 90, "livro": 75, "caldeirao": 45,
                "carvalho": 230,   # floresta do arqueiro (2026-12-02): árvore inteira com 2 galhos pintados (objeto com piso)
                # (2026-11-28) boca da caverna (recortada no magenta) e a névoa do Fobétor (fumaça preta no fundo
                # branco, sem recorte: o jogo desenha em "multiplicar" e o branco some)
                "entrada": 270, "nevoa": 128, "interior": 270}
# peças recortadas no conteúdo (a altura de FUNDO_ALTURA é a do objeto, não a da imagem)
RECORTADAS = {"bloco_beirada", "vala_beirada", "sala_mola", "feno", "feno_pilha", "cerca", "carroca", "tronco_caido", "pedra",
              "fogueira", "escada", "livro", "caldeirao", "entrada", "carvalho"}
# As peças da árvore são escaladas pela medida que importa para o encaixe (em px da arte):
TRONCO_LARGURA = 40   # largura do tronco
GALHO_ESPESSURA = 12  # espessura do galho (o topo dele é onde se pisa)
COPA_LARGURA = 190    # largura da copa (380 px na tela, como a copa desenhada pelo jogo)
FUNDO_CORES = 32   # cores por camada (paleta limitada, cara de 16 bits)


def remover_fundo(img: Image.Image, so_topo: bool = False, chave=None) -> Image.Image:
    """Devolve RGBA sem o fundo de cor lisa (detectado pelas bordas). so_topo: camadas de morros; se
    as 4 bordas derem uma cor diferente da borda de cima (paisagem demais embaixo e nos lados, como
    no pasto), vale a cor de cima."""
    img = img.convert("RGBA")
    a = np.asarray(img).astype(np.float32)
    borda = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    if np.median(borda[:, 3]) < 20:          # já é transparente
        return img
    cor = np.median(borda[:, :3], axis=0)
    if chave is not None:   # cor do fundo informada no ajuste (ex.: silhueta preta encostada nas bordas)
        cor = np.array(chave, dtype=np.float32)
    elif so_topo:
        topo = np.median(a[0][:, :3], axis=0)
        if np.sqrt(((topo - cor) ** 2).sum()) > 60:
            cor = topo
    dist = np.sqrt(((a[:, :, :3] - cor) ** 2).sum(axis=2))
    t0, t1 = 38.0, 95.0
    alfa = np.clip((dist - t0) / (t1 - t0), 0, 1)
    # tira o "vazamento" da cor do fundo nas bordas suaves
    canal = int(np.argmax(cor))
    if cor[canal] > 150 and cor[canal] - np.sort(cor)[1] > 60:
        outros = [c for c in range(3) if c != canal]
        limite = a[:, :, outros].max(axis=2)
        semi = alfa < 0.98
        a[:, :, canal] = np.where(semi, np.minimum(a[:, :, canal], limite), a[:, :, canal])
    # fundo magenta (arte com verde): tira o rosa das bordas suaves e das beiradas
    if cor[0] > 150 and cor[2] > 150 and cor[1] < 100:
        rb = np.minimum(a[:, :, 0], a[:, :, 2]); exc = np.maximum(0, rb - a[:, :, 1] - 10)
        borda_viz = alfa < 0.98
        viz = np.zeros_like(borda_viz)                          # pixels opacos colados no fundo
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)):
            viz |= np.roll(np.roll(alfa < .5, dy, 0), dx, 1)
        sel = borda_viz | viz
        a[:, :, 0] = np.where(sel, a[:, :, 0] - exc, a[:, :, 0])
        a[:, :, 2] = np.where(sel, a[:, :, 2] - exc, a[:, :, 2])
    a[:, :, 3] = alfa * 255
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def aplainar_luz(im: Image.Image, forca: float = 1.0) -> Image.Image:
    """Tira a variação de luz da esquerda para a direita (ex.: um lado alaranjado pelo sol), mantendo
    a textura e o escurecimento de cima para baixo: cada linha perde a média "borrada" na horizontal
    e ganha a média da linha. forca 1 = tudo plano; 0,5 = pela metade. A camada se repete, então o
    borrão dá a volta nas bordas."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    h, w = a.shape[:2]
    rgb, al = a[:, :, :3], a[:, :, 3:4] / 255.0
    r = max(4, w // 6)
    pad = np.concatenate([rgb[:, -r:], rgb, rgb[:, :r]], axis=1) * np.concatenate([al[:, -r:], al, al[:, :r]], axis=1)
    pa = np.concatenate([al[:, -r:], al, al[:, :r]], axis=1)
    cs = np.cumsum(np.pad(pad, ((0, 0), (1, 0), (0, 0))), axis=1)
    ca = np.cumsum(np.pad(pa, ((0, 0), (1, 0), (0, 0))), axis=1)
    soma = cs[:, 2 * r + 1:2 * r + 1 + w] - cs[:, :w]
    peso = ca[:, 2 * r + 1:2 * r + 1 + w] - ca[:, :w]
    borrao = soma / np.maximum(peso, 1e-3)
    media = (rgb * al).sum(axis=1, keepdims=True) / np.maximum(al.sum(axis=1, keepdims=True), 1e-3)
    novo = rgb + forca * (media - borrao)
    a[:, :, :3] = np.clip(novo, 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def tirar_claros(im: Image.Image, limite: int = 205) -> Image.Image:
    """Apaga os pixels quase brancos que sobram do fundo claro na borda de cima."""
    a = np.asarray(im.convert("RGBA")).copy()
    claro = a[:, :, :3].min(axis=2) > limite
    # perto da borda recortada, o capim misturado com o fundo claro também sai (o fio bege)
    vazio = a[:, :, 3] < 20
    perto = vazio.copy()
    for _ in range(10):
        perto = perto | np.roll(perto, 1, 0) | np.roll(perto, -1, 0) | np.roll(perto, 1, 1) | np.roll(perto, -1, 1)
    misturado = perto & (a[:, :, :3].min(axis=2) > limite * .6)
    a[:, :, 3] = np.where(claro | misturado, 0, a[:, :, 3])
    return Image.fromarray(a, "RGBA")


def emendar(im: Image.Image, frac: float = .12) -> Image.Image:
    """Faz a camada emendar na horizontal: as últimas colunas se misturam com as primeiras
    (a imagem perde essa faixa; a borda direita passa a continuar na esquerda)."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    w = a.shape[1]; k = max(2, int(w * frac))
    out = a[:, k:].copy()
    t = np.linspace(0, 1, k)[None, :, None]
    out[:, -k:] = a[:, w - k:] * (1 - t) + a[:, :k] * t
    return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")


def cortar(img: Image.Image) -> Image.Image:
    alfa = np.asarray(img)[:, :, 3]
    ys, xs = np.where(alfa > 25)
    if len(xs) == 0:
        return img
    return img.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1))


def ancora_pes(img: Image.Image) -> float:
    """x do centro dos pés: média das colunas opacas no quarto de baixo."""
    alfa = np.asarray(img)[:, :, 3].astype(np.float32)
    h = alfa.shape[0]
    baixo = alfa[int(h * 0.75):]
    pesos = baixo.sum(axis=0)
    if pesos.sum() == 0:
        return img.width / 2
    return float((pesos * np.arange(len(pesos))).sum() / pesos.sum())


def empacotar(quadros: list[tuple[str, Image.Image]], largura_max=2048, margem=2):
    """Empacota imagens em prateleiras. Devolve (folha, {nome: (x, y, w, h)})."""
    pos, x, y, linha = {}, margem, margem, 0
    larg = 0
    for nome, im in quadros:
        if x + im.width + margem > largura_max:
            x, y, linha = margem, y + linha + margem, 0
        pos[nome] = (x, y, im.width, im.height)
        x += im.width + margem
        linha = max(linha, im.height)
        larg = max(larg, x)
    folha = Image.new("RGBA", (larg, y + linha + margem), (0, 0, 0, 0))
    for nome, im in quadros:
        px, py, _, _ = pos[nome]
        folha.paste(im, (px, py))
    return folha, pos


# ordem das poses numa folha mista (poses_folha.png)
ORDEM_POSES = ["parado_1", "correr_1", "correr_2", "correr_3", "correr_4", "pular_1", "cair_1",
               "espada_1", "espada_2", "poder_1", "dano_1"]


def chave_quadro(arq: Path):
    m = re.match(r"^([a-z]+)(?:_(\d+|folha))?$", arq.stem.lower())
    if not m or (m.group(1) not in ANIMS and m.group(1) != "poses"):
        return None
    if m.group(2) == "folha":
        return m.group(1), "folha"
    if m.group(1) == "poses":
        return None
    return m.group(1), int(m.group(2) or 1)


def _faixas(ocupado: np.ndarray, folga: int, minimo: int) -> list[tuple[int, int]]:
    """Trechos contínuos ocupados, unindo vãos menores que `folga`."""
    faixas, ini, vazio = [], None, 0
    for i, o in enumerate(ocupado):
        if o:
            if ini is None:
                ini = i
            vazio = 0
        elif ini is not None:
            vazio += 1
            if vazio >= folga:
                faixas.append((ini, i - vazio + 1)); ini, vazio = None, 0
    if ini is not None:
        faixas.append((ini, len(ocupado) - vazio))
    return [(a, b) for a, b in faixas if b - a >= minimo]


def separar_folha(img: Image.Image) -> list[Image.Image]:
    """Recorta as poses de uma folha (já sem fundo): linhas, depois colunas."""
    alfa = np.asarray(img)[:, :, 3] > 25
    h, w = alfa.shape
    pecas = []
    for y0, y1 in _faixas(alfa.any(axis=1), max(4, h // 60), max(8, h // 12)):
        faixa = alfa[y0:y1]
        for x0, x1 in _faixas(faixa.any(axis=0), max(4, w // 120), max(8, w // 40)):
            pecas.append(cortar(img.crop((x0, y0, x1, y1))))
    return pecas


def scale2x(im: Image.Image) -> Image.Image:
    """Scale2x (EPX): dobra a pixel art arredondando as quinas em degrau, sem borrar."""
    a = np.asarray(im.convert("RGBA")); c = a.view(np.uint32)[:, :, 0]
    p = np.pad(c, 1, mode="edge"); E = p[1:-1, 1:-1]; B = p[:-2, 1:-1]; H = p[2:, 1:-1]; D = p[1:-1, :-2]; F = p[1:-1, 2:]
    e0 = np.where((D == B) & (B != F) & (D != H), D, E); e1 = np.where((B == F) & (B != D) & (F != H), F, E)
    e2 = np.where((D == H) & (D != B) & (H != F), D, E); e3 = np.where((H == F) & (D != H) & (B != F), F, E)
    o = np.empty((c.shape[0] * 2, c.shape[1] * 2), np.uint32)
    o[0::2, 0::2] = e0; o[0::2, 1::2] = e1; o[1::2, 0::2] = e2; o[1::2, 1::2] = e3
    return Image.fromarray(o.view(np.uint8).reshape(o.shape[0], o.shape[1], 4), "RGBA")


def preparar_pixel(grupo: str, pasta: Path, ajustes: dict, gifs: list[Path]) -> dict | None:
    """Modo pixel: quadros dos GIFs sem redimensionar, caixa e âncora comuns."""
    from PIL import ImageSequence
    chave = f"{grupo}/{pasta.name}"
    anims: dict[str, list[Image.Image]] = {}
    for arq in gifs:
        anim = arq.stem.lower()
        if arq.is_dir():   # pasta com os quadros soltos do PixelLab (frame_000.png...)
            quadros = [Image.open(f).convert("RGBA") for f in sorted(arq.glob("*.png"))]
        else:
            quadros = [f.convert("RGBA") for f in ImageSequence.Iterator(Image.open(arq))]
        escolha = ajustes.get(f"{chave}/{anim}", {}).get("quadros")
        if escolha:
            quadros = [quadros[i - 1] for i in escolha if 0 < i <= len(quadros)]
        anims[anim] = quadros
    if not anims:
        return None
    for _ in range(int(ajustes.get(chave, {}).get("suavizar", 0))):   # Scale2x: dobra a resolução com bordas lisas (pixels menores na tela)
        anims = {k: [scale2x(q) for q in v] for k, v in anims.items()}
    # caixa comum a todos os quadros
    caixas = [np.where(np.asarray(q)[:, :, 3] > 0) for qs in anims.values() for q in qs]
    caixas = [(xs.min(), ys.min(), xs.max() + 1, ys.max() + 1) for ys, xs in caixas if len(xs)]
    x0 = min(c[0] for c in caixas); y0 = min(c[1] for c in caixas)
    x1 = max(c[2] for c in caixas); y1 = max(c[3] for c in caixas)
    # âncora: pés do primeiro quadro do parado (ou da primeira animação)
    base = (anims.get("parado") or next(iter(anims.values())))[0]
    alfa = np.asarray(base)[:, :, 3] > 0
    ys, xs = np.where(alfa)
    pe_y = ys.max() + 1
    altura_boneco = pe_y - ys.min()
    faixa = alfa[pe_y - max(2, altura_boneco // 4):pe_y]
    pesos = faixa.sum(axis=0)
    pe_x = float((pesos * np.arange(len(pesos))).sum() / max(1, pesos.sum())) + 0.5
    itens = []
    for anim, qs in anims.items():
        for i, q in enumerate(qs, 1):
            itens.append((anim, i, f"{anim}_{i}", q.crop((x0, y0, x1, y1))))
    folha, pos = empacotar([(n, im) for _, _, n, im in itens])
    saida = DESTINO / f"{chave}.png"
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida, optimize=True)
    quadros: dict[str, list] = {}
    for anim, _, nome, _ in itens:
        x, y, w, h = pos[nome]
        quadros.setdefault(anim, []).append([x, y, w, h, round(pe_x - x0, 1), float(pe_y - y0)])
    alvo = float(ajustes.get(chave, {}).get("altura", PIXEL_ALTURA))
    resumo = ", ".join(f"{a} {len(q)}" for a, q in quadros.items())
    print(f"  {chave} (pixel): {resumo} -> {saida.relative_to(RAIZ)} ({saida.stat().st_size // 1024} KB)")
    return {"tipo": "personagem", "pixel": True, "img": f"{chave}.png",
            "escala": round(alvo / altura_boneco, 4), "quadros": quadros}


def preparar_personagem(grupo: str, pasta: Path, ajustes: dict) -> dict | None:
    chave = f"{grupo}/{pasta.name}"
    # GIF ou pasta com os quadros soltos do zip do PixelLab (frame_000.png...), com o nome da animação
    gifs = [a for a in sorted(pasta.iterdir()) if (a.suffix.lower() == ".gif" or a.is_dir()) and a.stem.lower() in ANIMS]
    cfg = PERSONAGEM[grupo]
    altura_jogo = ALTURA_ESPECIFICA.get(chave, cfg["altura"])
    atlas_h = cfg["atlas"]
    # (anim, n, nome, imagem, referência de altura)
    brutos = []
    for arq in sorted(pasta.iterdir()):
        if arq.suffix.lower() not in EXTS:
            continue
        stem = arq.stem.lower()
        k = chave_quadro(arq)
        if stem == "poses_folha":
            pecas = separar_folha(remover_fundo(Image.open(arq)))
            ref = max(p.height for p in pecas) if pecas else 1
            if len(pecas) != len(ORDEM_POSES):
                print(f"  aviso: {arq.name} tem {len(pecas)} poses; esperava {len(ORDEM_POSES)} (uso as primeiras)")
            for nome, im in zip(ORDEM_POSES, pecas):
                a, n = nome.split("_")
                brutos.append((a, 200 + int(n), nome, im, ref))
            continue
        if not k:
            continue
        if k[1] == "folha":
            pecas = separar_folha(remover_fundo(Image.open(arq)))
            ref = max(p.height for p in pecas) if pecas else 1
            print(f"  {arq.name}: {len(pecas)} poses")
            for i, im in enumerate(pecas, 1):
                brutos.append((k[0], 100 + i, f"{k[0]}_f{i}", im, ref))
            continue
        im = cortar(remover_fundo(Image.open(arq)))
        brutos.append((k[0], k[1], stem, im, im.height))
    itens = []
    for anim, n, nome, im, ref in brutos:
        aj = ajustes.get(f"{chave}/{nome}", {})
        fator = atlas_h * float(aj.get("escala", 1)) / ref
        im = im.resize((max(1, round(im.width * fator)), max(1, round(im.height * fator))), Image.LANCZOS)
        ax = ancora_pes(im) - float(aj.get("dx", 0))
        ay = im.height - float(aj.get("dy", 0))
        itens.append(((anim, n), nome, im, ax, ay))
    retrato = None
    for arq in pasta.iterdir():
        if arq.stem.lower() == "retrato" and arq.suffix.lower() in EXTS:
            im = cortar(remover_fundo(Image.open(arq)))
            if im.height > 900:
                im = im.resize((max(1, round(im.width * 900 / im.height)), 900), Image.LANCZOS)
            retrato = f"{chave}_retrato.png"
            (DESTINO / retrato).parent.mkdir(parents=True, exist_ok=True)
            im.save(DESTINO / retrato, optimize=True)
            print(f"  {chave}: retrato -> jogo/sprites/{retrato}")
    if gifs:
        r = preparar_pixel(grupo, pasta, ajustes, gifs)
        if r and retrato:
            r["retrato"] = retrato
        return r
    if not itens:
        return {"tipo": "personagem", "retrato": retrato, "quadros": {}} if retrato else None
    folha, pos = empacotar([(nome, im) for _, nome, im, _, _ in itens])
    saida = DESTINO / f"{chave}.png"
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida, optimize=True)
    quadros: dict[str, list] = {}
    for (anim, n), nome, im, ax, ay in sorted(itens, key=lambda t: t[0]):
        x, y, w, h = pos[nome]
        quadros.setdefault(anim, []).append([x, y, w, h, round(ax, 1), round(ay, 1)])
    print(f"  {chave}: {len(itens)} quadros -> {saida.relative_to(RAIZ)} ({saida.stat().st_size // 1024} KB)")
    r = {"tipo": "personagem", "img": f"{chave}.png", "escala": round(altura_jogo / atlas_h, 4), "quadros": quadros}
    if retrato:
        r["retrato"] = retrato
    return r


def tirar_fundo_azulado(im: Image.Image) -> Image.Image:
    """Fundo azul-escuro liso (e a sombra azulada) ligado à borda ou a áreas já transparentes vira
    transparente. O contorno preto e as escamas (avermelhados) ficam."""
    a = np.asarray(im.convert("RGBA")).copy()
    rgb = a[:, :, :3].astype(np.int32)
    # fundo azulado ou o halo arroxeado das faíscas (azul > verde, nada claro); o contorno preto
    # (verde quase zero) e as escamas avermelhadas (azul < verde) ficam
    fundo = ((rgb[:, :, 2] - rgb[:, :, 0] >= 5) & (rgb.max(axis=2) < 70)) | (a[:, :, 3] == 0)
    fundo |= (rgb[:, :, 2] >= rgb[:, :, 1] + 3) & (rgb[:, :, 1] >= 12) & (rgb.max(axis=2) < 60)
    fora = np.zeros(fundo.shape, bool)
    fora[0, :] = fundo[0, :]; fora[-1, :] = fundo[-1, :]; fora[:, 0] = fundo[:, 0]; fora[:, -1] = fundo[:, -1]
    fora |= a[:, :, 3] == 0
    while True:
        c = fora.copy()
        c[1:] |= fora[:-1]; c[:-1] |= fora[1:]; c[:, 1:] |= fora[:, :-1]; c[:, :-1] |= fora[:, 1:]
        c &= fundo
        if (c == fora).all():
            break
        fora = c
    a[fora, 3] = 0
    return Image.fromarray(a, "RGBA")


def tirar_xadrez(im: Image.Image) -> Image.Image:
    """Algumas IAs desenham o xadrez da transparência como fundo de verdade. Apaga os quadrados
    cinza (pouca cor) ligados à borda da imagem, sem tocar no desenho."""
    a = np.asarray(im.convert("RGBA")).copy()
    rgb = a[:, :, :3].astype(np.int32)
    cinza = (rgb.max(axis=2) - rgb.min(axis=2) < 16) & (rgb.mean(axis=2) > 34)
    fora = np.zeros(cinza.shape, bool)
    fora[0, :] = cinza[0, :]; fora[-1, :] = cinza[-1, :]; fora[:, 0] = cinza[:, 0]; fora[:, -1] = cinza[:, -1]
    while True:
        c = fora.copy()
        c[1:] |= fora[:-1]; c[:-1] |= fora[1:]; c[:, 1:] |= fora[:, :-1]; c[:, :-1] |= fora[:, 1:]
        c &= cinza
        if (c == fora).all():
            break
        fora = c
    a[fora, 3] = 0
    return Image.fromarray(a, "RGBA")


CORTE_PESCOCO = .29   # cabeças: corta o pescoço desenhado (o que fica atrás desta fração da largura)


def ajustar_peca(nome: str, im: Image.Image) -> Image.Image:
    """Cabeça sem pescoço (o jogo desenha o pescoço) e corpo enrolado sem o toco no alto."""
    a = np.asarray(im).copy()
    h, w = a.shape[:2]
    if nome.startswith("cabeca"):
        # as cabeças atuais já vêm sem pescoço; tira as faíscas soltas (o jogo anima faíscas)
        op = a[:, :, 3] > 0
        def viz(m):
            c = m.copy(); c[1:] |= m[:-1]; c[:-1] |= m[1:]; c[:, 1:] |= m[:, :-1]; c[:, :-1] |= m[:, 1:]; return c
        ys, xs = np.where(op & (a[:, :, :3].max(axis=2) < 110))
        if len(xs):
            m = np.zeros_like(op); m[int(np.median(ys)), int(np.median(xs))] = True
            while True:
                c = viz(m) & op
                if (c == m).all():
                    break
                m = c
            a[~m, 3] = 0
        return cortar(Image.fromarray(a, "RGBA"))
    if nome == "corpo_com_toco":
        al = a[:, :, 3] > 0
        tem = al.any(axis=0)
        topo = np.where(tem, al.argmax(axis=0), h)
        cols = np.where(tem)[0]
        meio = cols[(cols > cols.min() + (cols.max() - cols.min()) * .2) & (cols < cols.max() - (cols.max() - cols.min()) * .2)]
        linha = int(np.median(topo[meio]))
        toco = np.where(topo < linha - 8)[0]
        toco = toco[(toco > cols.min() + 10) & (toco < cols.max() - 10)]
        if len(toco):
            x0, x1 = toco.min() - 1, toco.max() + 2
            a[: linha + 1, x0:x1, 3] = 0
        return Image.fromarray(a, "RGBA")
    return im


def gomo_do_corpo(corpo: Image.Image) -> Image.Image:
    """Faixa do anel do meio do rolo (larga), para o pescoço ter a mesma escama do corpo."""
    w, h = corpo.size
    alt = int(w * .15)
    cy = int(h * .58)
    return corpo.crop((int(w * .3), cy - alt // 2, int(w * .7), cy + alt // 2))


def tapar_buracos(im: Image.Image, cor=(232, 96, 26)) -> Image.Image:
    """Buracos transparentes cercados de desenho (ex.: o miolo do anel do gomo) viram lava."""
    a = np.asarray(im).copy()
    vazio = a[:, :, 3] == 0
    fora = np.zeros_like(vazio)
    fora[0, :] = vazio[0, :]; fora[-1, :] = vazio[-1, :]; fora[:, 0] = vazio[:, 0]; fora[:, -1] = vazio[:, -1]
    while True:
        cresce = fora.copy()
        cresce[1:] |= fora[:-1]; cresce[:-1] |= fora[1:]; cresce[:, 1:] |= fora[:, :-1]; cresce[:, :-1] |= fora[:, 1:]
        cresce &= vazio
        if (cresce == fora).all():
            break
        fora = cresce
    buraco = vazio & ~fora
    a[buraco] = (*cor, 255)
    return Image.fromarray(a, "RGBA")


def preparar_partes(pasta: Path) -> dict | None:
    chave = f"chefes/{pasta.name}"
    itens = []
    caixas = {}   # caixa de cada peça na imagem original (para alinhar camadas, ex.: rolo_frente sobre rolo_tras)
    for arq in sorted(pasta.iterdir()):
        nome = arq.stem.lower()
        if arq.suffix.lower() not in EXTS or nome not in PARTES_LADO:
            continue
        original = Image.open(arq)
        if original.mode == "RGBA":
            caixas[nome] = original.getbbox()
        borda = np.concatenate([np.asarray(original.convert("RGB"))[0], np.asarray(original.convert("RGB"))[:, 0]]).astype(int)
        if nome == "corpo" and np.median(borda[:, 2] - borda[:, 0]) >= 6 and np.median(borda.max(axis=1)) < 70:
            im = tirar_fundo_azulado(original)          # fundo azul-escuro liso (sombra junto)
            aa = np.asarray(im).copy(); op = aa[:, :, 3] > 0   # fica só o corpo (tira faíscas soltas)
            def viz(m):   # vizinhos em cruz
                c = m.copy(); c[1:] |= m[:-1]; c[:-1] |= m[1:]; c[:, 1:] |= m[:, :-1]; c[:, :-1] |= m[:, 1:]; return c
            er = op.copy()
            for _ in range(14):   # afina: faíscas presas por um fiozinho de brilho se soltam
                er = ~viz(~er)
            hh, ww = op.shape; corpo_m = np.zeros_like(op); corpo_m[int(hh * .75), int(ww * .5)] = True
            while True:
                c = viz(corpo_m) & er
                if (c == corpo_m).all():
                    break
                corpo_m = c
            for _ in range(16):   # devolve a borda do corpo
                corpo_m = viz(corpo_m) & op
            aa[~corpo_m, 3] = 0
            im = cortar(Image.fromarray(aa, "RGBA"))
        elif original.mode != "RGBA" and np.median(borda.max(axis=1) - borda.min(axis=1)) < 16:
            im = cortar(tirar_xadrez(original))          # fundo de xadrez cinza desenhado
        else:
            im = cortar(_sem_verde(remover_fundo(original)))
        if max(original.size) <= (260 if nome in ("corpo", "rolo_tras", "rolo_frente") else 160):
            px = im   # já é pixel art (ex.: PixelLab): usa como veio, sem reduzir de novo
        else:
            lado = PARTES_PIXEL[nome]
            f = lado / max(im.width, im.height)
            px = pixelizar(im, max(1, round(im.width * f)), max(1, round(im.height * f)), 40)
        if nome == "gomo":
            px = tapar_buracos(px)
        itens.append((nome, px))
    if not itens:
        return None
    itens = [(n, ajustar_peca(n, im)) for n, im in itens]
    # faixa do corpo: a imagem própria (versão 4: costas de lava em cima, barriga embaixo) ou, sem
    # ela, um pedaço do rolo (versão 3)
    faixa = dict(itens).pop("faixa_corpo", None)
    itens = [(n, im) for n, im in itens if n != "faixa_corpo"]
    corpo = dict(itens).get("corpo")
    if faixa is not None:
        itens.append(("gomo_corpo", faixa))
    elif corpo is not None:
        itens.append(("gomo_corpo", gomo_do_corpo(corpo)))
    folha, pos = empacotar(itens)
    saida = DESTINO / f"{chave}.png"
    saida.parent.mkdir(parents=True, exist_ok=True)
    folha.save(saida, optimize=True)
    print(f"  {chave}: partes {', '.join(n for n, _ in itens)} -> {saida.relative_to(RAIZ)}")
    # ponto do pescoço de cada cabeça (centro do desenho no quarto de trás e de baixo), em fração
    # cabeças da versão 4 (busto virado para a direita, pescoço descendo até o corte embaixo):
    # [x, y do meio do corte, grossura do pescoço (fração da altura), ângulo do pescoço (radianos,
    # do corte para o crânio)]. O jogo põe o corte na ponta do corpo e gira a cabeça por esse ângulo.
    pescocos = {}
    for n, im in itens:
        if n.startswith("cabeca"):
            al = np.asarray(im)[:, :, 3] > 0
            h, w = al.shape
            linhas = np.where(al.any(axis=1))[0]
            yb, yt = int(linhas.max()), int(linhas.min())
            # cabeça SEM pescoço (editada no Pixelorama, 2026-11-14): o ponto mais de trás fica no meio da
            # altura (no busto ele fica embaixo, no fim do pescoço). Aí o corpo entra por trás, um pouco
            # abaixo do meio, escondido sob o crânio; ângulo fixo de -0,5 (o pescoço chega de trás e de baixo).
            cols = np.where(al.any(axis=0))[0]; xm = int(cols.min())
            tras_y = np.where(al[:, xm:xm + 4].any(axis=1))[0]
            if tras_y.mean() < yt + (yb - yt) * .7:
                faixa_t = np.where(al[:, : xm + 8].any(axis=1))[0]
                alto = int(faixa_t.max() - faixa_t.min() + 1)
                cy = float(faixa_t.mean() + alto * .15)
                pescocos[n] = [round((xm + 4) / w, 3), round(cy / h, 3), round(alto * .62 / h, 3), -0.5]
                continue
            faixa_b = np.where(al[max(yt, yb - 2): yb + 1].any(axis=0))[0]
            cx, cy = float(faixa_b.mean()), float(yb)
            ys, xs = np.where(al[: yt + (yb - yt) // 2])   # metade de cima: o crânio
            ang = float(np.arctan2(ys.mean() - cy, xs.mean() - cx))
            linha = al[max(yt, yb - 4)]                       # largura um pouco acima do corte,
            x0 = x1 = int(round(cx))                          # só no trecho contínuo do pescoço
            while x0 > 0 and linha[x0 - 1]: x0 -= 1
            while x1 < w - 1 and linha[x1 + 1]: x1 += 1
            grossura = (x1 - x0 + 1) * abs(np.sin(ang))
            pescocos[n] = [round(cx / w, 3), round((cy + 1) / h, 3), round(grossura / h, 3), round(ang, 3)]
    # corpo enrolado: ponto de onde sai o pescoço (o topo do desenho), em fração da imagem
    for n, im in itens:
        if n == "corpo":
            al = np.asarray(im)[:, :, 3] > 0
            hh, ww = al.shape
            tem = al.any(axis=0)
            topo = np.where(tem, al.argmax(axis=0), hh)
            cols = np.where(tem)[0]
            x = int(ww * .47)
            pescocos["corpo"] = [round(x / ww, 3), round((float(topo[x]) + hh * .05) / hh, 3)]
    # camada da frente do rolo: onde ela fica dentro da camada de trás (px da arte)
    deslocs = {}
    if "rolo_frente" in caixas and "rolo_tras" in caixas:
        deslocs["rolo_frente"] = [caixas["rolo_frente"][0] - caixas["rolo_tras"][0], caixas["rolo_frente"][1] - caixas["rolo_tras"][1]]
    return {"tipo": "partes", "pixel": True, "img": f"{chave}.png", "partes": {n: list(pos[n]) for n, _ in itens},
            "pescocos": pescocos, "deslocs": deslocs}


def pixelizar(im: Image.Image, largura: int, altura: int, cores: int) -> Image.Image:
    """Reduz para a grade da pixel art (média de cada bloco), limita a paleta e deixa a
    transparência só ligada ou desligada."""
    tem_alfa = im.mode == "RGBA"
    # pré-multiplica a transparência para a cor do fundo removido não vazar na média dos blocos
    pequeno = (im.convert("RGBa").resize((largura, altura), Image.BOX).convert("RGBA") if tem_alfa
               else im.resize((largura, altura), Image.BOX))
    rgb = pequeno.convert("RGB").quantize(colors=cores, method=Image.Quantize.MEDIANCUT,
                                          dither=Image.Dither.NONE).convert("RGB")
    if not tem_alfa:
        return rgb
    alfa = pequeno.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    rgb.putalpha(alfa)
    return rgb


def _colunas(alfa: np.ndarray):
    """Para cada coluna: primeira e última linha opacas (-1 se a coluna é vazia)."""
    op = alfa > 0
    tem = op.any(axis=0)
    topo = np.where(tem, op.argmax(axis=0), -1)
    fundo = np.where(tem, op.shape[0] - 1 - op[::-1].argmax(axis=0), -1)
    return topo, fundo


def preparar_peca_arvore(nome: str, im: Image.Image, info: dict, tam: dict | None = None) -> tuple[Image.Image, int, int, dict]:
    """Mede e escala as peças da árvore para encaixarem. Devolve (imagem, largura, altura, meta).
    tam: tamanhos da fase (ajuste "fundos/<fase>/arvore": tronco, galho e copa, em px da arte)."""
    tam = tam or {}
    TL = float(tam.get("tronco", TRONCO_LARGURA)); GE = float(tam.get("galho", GALHO_ESPESSURA))
    a = np.asarray(im)[:, :, 3]
    h, w = a.shape
    meta = {}
    if nome == "arvore_galho":
        topo, fundo = _colunas(a)
        # tira o pedaço de tronco grudado na esquerda (colunas que vão do alto ao pé da imagem)
        ini = 0
        while ini < w // 3 and (topo[ini] < 0 or topo[ini] < h * .08):
            ini += 1
        im = cortar(im.crop((ini, 0, w, h)))
        a = np.asarray(im)[:, :, 3]; h, w = a.shape
        topo, fundo = _colunas(a)
        meio = slice(int(w * .2), int(w * .7))
        t_med = float(np.median(topo[meio])); esp = float(np.median(fundo[meio] - topo[meio]))
        f = GE / max(1.0, esp)
        meta["topo"] = round(t_med * f, 1)                  # onde fica o topo do galho, em px da arte
    elif nome.startswith("arvore_inteira"):
        # (2026-12-02, Erick) árvore inteira: mede onde a copa termina e o tronco (centro e largura) para o jogo
        # encaixar os galhos; a altura vem do ajuste "inteira" (px da arte; na tela é o dobro)
        im = cortar(im)
        a = np.asarray(im)[:, :, 3]; h, w = a.shape
        larg = (a > 25).sum(axis=1); lm = larg.max(); y = int(np.argmax(larg))
        while y < h - 1 and larg[y] > lm * .3:
            y += 1
        copa = y / h
        larguras, centros = [], []
        for yy in range(int(h * (copa + (.8 - copa) * .3)), int(h * .75)):
            cols = np.where(a[yy] > 25)[0]
            if len(cols):
                larguras.append(cols.max() - cols.min() + 1); centros.append((cols.max() + cols.min()) / 2)
        meta["copa"] = round(copa, 4)
        meta["tronco"] = round(float(np.median(larguras)) / w, 4) if larguras else .15
        meta["cx"] = round(float(np.median(centros)) / w, 4) if centros else .5
        f = float(tam.get("inteira", 260)) / max(1.0, h)
    elif nome == "arvore_tronco":
        im = cortar(im)
        a = np.asarray(im)[:, :, 3]; h, w = a.shape
        larg = float(np.median((a > 0).sum(axis=1)))
        f = TL / max(1.0, larg)
        info["tronco"] = True
    elif nome.startswith("arvore_copa"):
        # tira o toco de tronco embaixo da copa (linhas bem mais estreitas que a copa)
        im = cortar(im)
        a = np.asarray(im)[:, :, 3]; h, w = a.shape
        larg = (a > 25).sum(axis=1)
        fim = h
        while fim > h // 2 and larg[fim - 1] < larg.max() * .3:
            fim -= 1
        im = cortar(im.crop((0, 0, w, fim)))
        # o toco que sobra entre as folhas de baixo: apaga o trecho estreito no meio, linha a linha
        # (o tronco do jogo entra por trás da copa)
        arr = np.asarray(im).copy(); h, w = arr.shape[:2]; meio = w // 2
        for y in range(h - 1, int(h * .6), -1):
            op = arr[y, :, 3] > 25
            if not op[meio]:
                continue
            l = meio
            while l > 0 and op[l - 1]: l -= 1
            r = meio
            while r < w - 1 and op[r + 1]: r += 1
            if r - l + 1 > w * .12:
                break   # chegou nas folhas
            arr[y, l:r + 1, 3] = 0
        im = Image.fromarray(arr, "RGBA")
        a = np.asarray(im)[:, :, 3]; h, w = a.shape
        f = float(tam.get("copa", COPA_LARGURA)) / max(1.0, w)
    else:  # raiz: o tronco no alto da raiz tem de ter a largura do tronco
        im = cortar(im)
        a = np.asarray(im)[:, :, 3]; h, w = a.shape
        faixa = a[: max(2, int(h * .06))]
        larg = float(np.median((faixa > 0).sum(axis=1)))
        f = TL / max(1.0, larg)
        # onde está o centro do tronco na raiz (fração da largura)
        cols = np.where((faixa > 0).any(axis=0))[0]
        meta["centro"] = round(float(cols.mean()) / w, 3) if len(cols) else .5
    return im, max(1, round(w * f)), max(1, round(h * f)), meta


def fundo_verde_arvore(arq: Path) -> bool:
    """A peça foi gerada com recorte verde (floresta) e não magenta (pasto)?"""
    rgb = np.asarray(Image.open(arq).convert("RGB"))
    return int(np.argmax(np.median(rgb[0], axis=0))) == 1


def preparar_fundo(pasta: Path, ajustes: dict) -> dict | None:
    chave = f"fundos/{pasta.name}"
    camadas, metas, info = {}, {}, {}
    for arq in sorted(pasta.iterdir()):
        nome = arq.stem.lower()
        if arq.suffix.lower() not in EXTS or re.sub(r"\d+$", "", nome) not in FUNDO_ALTURA:
            continue
        im = Image.open(arq)
        aj = ajustes.get(f"{chave}/{nome}", {})
        base_nome = re.sub(r"\d+$", "", nome)
        if not aj and base_nome in ("perto", "longe"):   # continuação (perto2, perto3...): os ajustes do perto
            aj = ajustes.get(f"{chave}/{base_nome}", {})
        if aj.get("corteTopo"):            # ex.: tirar a crosta clara de cima do chão
            im = im.crop((0, round(im.height * float(aj["corteTopo"])), im.width, im.height))
        if aj.get("corteBaixo"):           # ex.: faixa de chão que o Gemini pôs embaixo do objeto
            im = im.crop((0, 0, im.width, round(im.height * (1 - float(aj["corteBaixo"])))))
        transparente = (base_nome if base_nome in ("perto", "longe") else nome) in ("longe", "perto", "capim", "frente", "prado", "prado_vala", "sala_chao", "bloco_chao", "cipos") or nome in RECORTADAS or nome.startswith("arvore_")
        if transparente:
            camada = (base_nome if base_nome in ("perto", "longe") else nome) in ("longe", "perto", "capim", "frente", "prado", "prado_vala", "sala_chao", "bloco_chao", "bloco_beirada")   # paisagem embaixo: a cor do fundo vem do topo
            rgb = np.asarray(im.convert("RGB"))
            borda = np.concatenate([rgb[0], rgb[:, 0]])
            fundo_verde = int(np.argmax(np.median(borda, axis=0))) == 1
            if camada and int(np.argmax(np.median(rgb[0], axis=0))) != 1:
                fundo_verde = False   # recorte magenta (pasto): o verde é da arte
            im = remover_fundo(im, so_topo=camada, chave=aj.get("chave"))
            # (2026-12-12) em sequência (perto, perto2...), as bordas continuam a imagem vizinha: sem emendar
            seq = base_nome in ("perto", "longe") and any(pasta.glob(base_nome + "2.*"))
            if camada and aj.get("emendar") and not seq:   # camada que não emendou bem nas laterais
                im = emendar(im, float(aj["emendar"]))
            if aj.get("semRoxo"):   # restos do magenta misturado com sombra (roxo escuro): transparentes
                arr = np.asarray(im).copy(); r, g_, b = (arr[:, :, i].astype(int) for i in range(3))
                arr[:, :, 3] = np.where((r > g_ + 45) & (b > g_ + 45), 0, arr[:, :, 3])
                im = Image.fromarray(arr, "RGBA")
            if nome in RECORTADAS:   # objeto: só o conteúdo (sem a sobra de fundo em volta)
                im = cortar(im)
            if aj.get("tirarClaros"):   # fundo claro (branco): limpa o fio que sobra na borda
                im = tirar_claros(im, int(aj["tirarClaros"]))
            if aj.get("fecharBuracos"):   # (2026-11-21) flor branca no meio do capim não é fundo: só some o que fica acima do capim
                a = np.asarray(im).copy(); solido = a[:, :, 3] >= 128; h = a.shape[0]; n = 15
                cheio = np.ones_like(solido)   # linha y e as n seguintes todas opacas
                for k in range(n): cheio[:h - k] &= solido[k:]
                cheio[h - n:] = False
                ini = np.where(cheio.any(axis=0), cheio.argmax(axis=0), h)
                abaixo = np.arange(h)[:, None] >= ini[None, :]
                a[:, :, 3] = np.where(abaixo, 255, a[:, :, 3])
                im = Image.fromarray(a, "RGBA")
            if aj.get("aplainar"):   # luz igual de um lado ao outro (a camada se repete)
                im = aplainar_luz(im, float(aj["aplainar"]))
            if fundo_verde:   # tira o halo verde que sobra nas bordas (o fundo verde exige arte sem verde)
                a = np.asarray(im).copy()
                a[:, :, 1] = np.minimum(a[:, :, 1], np.maximum(a[:, :, 0], a[:, :, 2]))
                # brilho (brasa) misturado com o verde vira amarelo-esverdeado: puxa para laranja
                r, g, bl = (a[:, :, i].astype(np.int32) for i in range(3))
                amarelado = (g > r * 0.8) & (g > bl + 30)
                a[:, :, 1] = np.where(amarelado, (r * 0.55).astype(np.uint8), a[:, :, 1])
                im = Image.fromarray(a, "RGBA")
        else:
            im = im.convert("RGB")
        if nome.startswith("arvore_"):
            im, largura, alvo, meta = preparar_peca_arvore(nome, im, info, ajustes.get(f"{chave}/arvore"))
            if meta:
                metas[nome] = meta
        else:
            alvo = int(aj.get("altura", FUNDO_ALTURA[re.sub(r"\d+$", "", nome)]))
            largura = max(1, round(im.width * alvo / im.height))
        if aj.get("semPixel"):   # pintura lisa (Erick, 2026-11-21: chão sem pixel art): só reduz, sem paleta
            # pré-multiplicado: a cor dos pixels transparentes (o magenta) não vaza para a borda ao reduzir
            im = im.convert("RGBA").convert("RGBa").resize((largura, alvo), Image.LANCZOS).convert("RGBA")
            # e o rosa que o magenta deixou na própria borda da arte (até 4 px da transparência) vira a cor vizinha
            a = np.asarray(im).astype(np.int32); op = a[:, :, 3] > 8; perto = ~op
            for _ in range(4):
                v = perto.copy(); v[1:] |= perto[:-1]; v[:-1] |= perto[1:]; v[:, 1:] |= perto[:, :-1]; v[:, :-1] |= perto[:, 1:]; perto = v
            exc = np.maximum(0, np.minimum(a[:, :, 0], a[:, :, 2]) - a[:, :, 1])
            m = perto & op
            if nome != "ceu" and (~op).any():   # camada recortada: magenta forte em qualquer lugar (o céu tem rosa de verdade)
                m |= (a[:, :, 0] > a[:, :, 1] + 50) & (a[:, :, 2] > a[:, :, 1] + 50)
            a[:, :, 0] = np.where(m, a[:, :, 0] - exc, a[:, :, 0]); a[:, :, 2] = np.where(m, a[:, :, 2] - exc, a[:, :, 2])
            im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
            if aj.get("semMagenta"):   # (2026-11-21, pasto de dia: não há rosa nem roxo na arte) o que puxa para magenta é fundo
                # pega a cor dos vizinhos (apagar deixava furinhos na beira dos morros); o alfa fica
                a = np.asarray(im).astype(np.float32); r, g_, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]; lim = int(aj["semMagenta"])
                ruim = (r > g_ + lim) & (b > g_ + lim) & (a[:, :, 3] > 0)
                if aj.get("semCinza"):   # morros claros: o cinza-arroxeado escuro que o magenta deixou nos vales também
                    ruim |= (a[:, :, 3] > 0) & ((r + g_ + b) / 3 < float(aj["semCinza"])) & (g_ <= r + 8)
                    ruim |= (a[:, :, 3] > 0) & (b > g_ + 20) & (r >= g_ - 12)   # e o lilás (magenta com o azul da névoa)
                tem = (a[:, :, 3] > 0) & ~ruim
                cor = np.where(tem[:, :, None], a[:, :, :3], 0)
                for _ in range(40):
                    if not (ruim & ~tem).any(): break
                    soma = np.zeros_like(cor); n = np.zeros(tem.shape, np.float32)
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        t = np.roll(np.roll(tem, dy, 0), dx, 1); soma += np.where(t[:, :, None], np.roll(np.roll(cor, dy, 0), dx, 1), 0); n += t
                    novo = ruim & ~tem & (n > 0); cor[novo] = soma[novo] / n[novo][:, None]; tem |= novo
                a[:, :, :3] = np.where((ruim & tem)[:, :, None], cor, a[:, :, :3])
                im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
            if aj.get("bordaCor"):   # a borda (N px) pega a cor de dentro: some o fio cinza que o magenta deixa na crista
                a = np.asarray(im).astype(np.float32); op = a[:, :, 3] >= 250; den = op.copy()
                for _ in range(int(aj["bordaCor"])):
                    den[1:] &= op[:-1] | ~den[1:]; den = den & np.roll(op, 1, 0) & np.roll(op, -1, 0) & np.roll(op, 1, 1) & np.roll(op, -1, 1); op = den.copy()
                cor = np.where(den[:, :, None], a[:, :, :3], 0); tem = den.copy()
                for _ in range(int(aj["bordaCor"]) + 20):   # espalha a cor de dentro para a borda
                    soma = np.zeros_like(cor); n = np.zeros(tem.shape, np.float32)
                    for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        t = np.roll(np.roll(tem, dy, 0), dx, 1); soma += np.where(t[:, :, None], np.roll(np.roll(cor, dy, 0), dx, 1), 0); n += t
                    novo = ~tem & (n > 0); cor[novo] = soma[novo] / n[novo][:, None]; tem |= novo
                troca = ~den & (a[:, :, 3] > 0) & tem
                a[:, :, :3][troca] = cor[troca]
                im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
            if aj.get("bordaDura"):   # borda firme: some o halo escuro/claro meio transparente que a arte trouxe
                a = np.asarray(im).copy(); op = a[:, :, 3] >= 150
                ero = op.copy(); ero[1:] &= op[:-1]; ero[:-1] &= op[1:]; ero[:, 1:] &= op[:, :-1]; ero[:, :-1] &= op[:, 1:]
                a[:, :, 3] = np.where(ero, 255, 0)
                im = Image.fromarray(a, "RGBA")
        else:
            im = pixelizar(im, largura, alvo, int(aj.get("cores", FUNDO_CORES)))
        if nome.startswith("arvore_") and not fundo_verde_arvore(arq):
            # peças da árvore com recorte magenta: casca e folhas não têm roxo, então qualquer tom
            # arroxeado que sobrou é resto do fundo (contorno e buracos da copa)
            a = np.asarray(im).astype(np.int32)
            exc = np.maximum(0, a[:, :, 2] - a[:, :, 1])
            a[:, :, 0] = np.maximum(0, a[:, :, 0] - exc); a[:, :, 2] -= exc
            if nome.startswith("arvore_copa"):   # folhas opacas (sem ver o tronco através delas)
                a[:, :, 3] = np.where(a[:, :, 3] > 90, 255, 0)
            if aj.get("semRosa"):   # (2026-12-02) fios de musgo que pegaram o rosa do fundo: viram bege-oliva
                rosa = (a[:, :, 0] > a[:, :, 1] + 18) & (a[:, :, 2] > a[:, :, 1] - 10) & (a[:, :, 3] > 0)
                g_ = a[:, :, 1]
                a[:, :, 0] = np.where(rosa, (a[:, :, 0] + g_) // 2 + 12, a[:, :, 0])
                a[:, :, 2] = np.where(rosa, (g_ * 7) // 10, a[:, :, 2])
            im = Image.fromarray(a.astype(np.uint8), "RGBA")
        if nome in RECORTADAS:   # objeto do pasto: o rosa do magenta que sobrou na borda sai (2026-11-21)
            a = np.asarray(im).astype(np.int32)
            rosa = (a[:, :, 0] > a[:, :, 1] + 20) & (a[:, :, 2] > a[:, :, 1] - 8)
            for _ in range(2):   # duas passadas: o contorno rosado costuma ter 2 px
                op = a[:, :, 3] > 0
                viz = np.zeros_like(op)   # encosta num pixel transparente
                viz[1:] |= ~op[:-1]; viz[:-1] |= ~op[1:]; viz[:, 1:] |= ~op[:, :-1]; viz[:, :-1] |= ~op[:, 1:]
                a[:, :, 3] = np.where(rosa & viz, 0, a[:, :, 3])
            if aj.get("semRosa"):   # objeto sem roxo na arte: tira o tom rosado de dentro também
                exc = np.maximum(0, a[:, :, 2] - (a[:, :, 1] * 4) // 5)
                a[:, :, 0] = np.maximum(0, a[:, :, 0] - exc); a[:, :, 2] -= exc
            if aj.get("baseSuave"):   # (Erick, 2026-11-21) a base escura pintada some aos poucos no capim do jogo
                h = a.shape[0]; y0 = h * (1 - float(aj["baseSuave"]))
                t = np.clip((np.arange(h) - y0) / (h - y0), 0, 1)[:, None]
                lum = (a[:, :, 0] * 3 + a[:, :, 1] * 6 + a[:, :, 2]) / 10
                escuro = np.clip((110 - lum) / 60, 0, 1)
                peso = escuro * np.sqrt(t) if aj.get("baseForte") else t * escuro   # baseForte: o escuro some já no começo da faixa
                a[:, :, 3] = (a[:, :, 3] * (1 - np.maximum(peso, t * t))).astype(a.dtype)
            im = Image.fromarray(a.astype(np.uint8), "RGBA")
        if aj.get("fadeDireita"):   # (2026-11-28) a beira da direita some aos poucos (o teto da boca da caverna)
            a = np.asarray(im.convert("RGBA")).astype(np.float32); w_ = a.shape[1]; n = max(1, int(w_ * float(aj["fadeDireita"])))
            a[:, w_ - n:, 3] *= np.linspace(1, 0, n)[None, :] ** 1.5
            im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
        if aj.get("casarCom"):   # (2026-11-21) o capim da peça fica com as cores do capim de outra camada (ex.: o prado)
            ref = DESTINO / chave / f"{aj['casarCom']}.png"
            if not ref.exists():
                ref = ref.with_suffix(".webp")
            if ref.exists():
                r_ = np.asarray(Image.open(ref).convert("RGBA")).astype(np.float32)
                a = np.asarray(im.convert("RGBA")).astype(np.float32)
                verde = lambda m: (m[:, :, 3] > 200) & (m[:, :, 1] >= m[:, :, 0] * .85) & (m[:, :, 1] > m[:, :, 2])   # verde e amarelo-palha, não a terra
                mr, ma = verde(r_), verde(a)
                if mr.any() and ma.any():
                    for c in range(3):
                        sa, sr = a[:, :, c][ma], r_[:, :, c][mr]
                        a[:, :, c] = np.where(ma, (a[:, :, c] - sa.mean()) / max(sa.std(), 1) * sr.std() + sr.mean(), a[:, :, c])
                    im = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
        # (2026-12-12) pintura lisa (semPixel) vai em WebP: ~8x menor que PNG (o celular baixa bem menos); pixel art fica PNG
        webp = bool(aj.get("semPixel"))
        saida = DESTINO / chave / (f"{nome}.webp" if webp else f"{nome}.png")
        saida.parent.mkdir(parents=True, exist_ok=True)
        if webp:
            im.save(saida, "WEBP", quality=88, method=6)
            velho = saida.with_suffix(".png")
            if velho.exists():
                velho.unlink()   # o PNG antigo da mesma camada sai
        else:
            im.save(saida, optimize=True)
        camadas[nome] = f"{chave}/{saida.name}"
        print(f"  {chave}/{nome}: {im.width}x{im.height} {'webp' if webp else 'pixel'} ({saida.stat().st_size // 1024} KB)")
    if not camadas:
        return None
    r = {"tipo": "fundo", "pixel": FUNDO_PIXEL, "camadas": camadas}
    if metas:
        r["meta"] = metas
    return r


OBJETO_ALTURA = {"altar": 27, "bau": 24, "mimico": 32, "placa": 35, "fogo": 24, "bola_fogo": 18, "bola_agua": 16, "chama": 20, "pingente": 40,
                 "cogumelo_mola": 24, "cogumelo_danca": 20, "cogumelo_azul": 15, "cogumelo_grande": 60, "fundo_sala": 210}   # altura dos objetos em px da arte (tela = o dobro)
OBJETO_OPACO = {"fundo_sala"}   # objetos que são fundos pintados, sem transparência
MAPA_TAMANHO = (640, 360)        # mapa do mundo em pixel art (cada pixel = 1,5 na tela)


def _sem_verde(im: Image.Image) -> Image.Image:
    a = np.asarray(im).copy()
    a[:, :, 1] = np.minimum(a[:, :, 1], np.maximum(a[:, :, 0], a[:, :, 2]))
    return Image.fromarray(a, "RGBA")


def preparar_objeto(pasta: Path) -> dict | None:
    """Objetos com estados (ex.: altar apagado/aceso): mesma caixa para todos os estados, para
    não pularem ao trocar. Aceita "altar_aceso.png" ou "aceso.png"."""
    chave = f"objetos/{pasta.name}"
    if pasta.name == "itens":   # (2026-11-28) ícones da Mochila: já vêm em pixel art (PixelLab); só corta a sobra
        camadas = {}
        for arq in sorted(pasta.iterdir()):
            if arq.suffix.lower() != ".png":
                continue
            im = Image.open(arq).convert("RGBA"); im = im.crop(im.getbbox() or (0, 0, im.width, im.height))
            saida = DESTINO / chave / f"{arq.stem.lower()}.png"
            saida.parent.mkdir(parents=True, exist_ok=True)
            im.save(saida, optimize=True)
            camadas[arq.stem.lower()] = f"{chave}/{arq.stem.lower()}.png"
            print(f"  {chave}/{arq.stem.lower()}: {im.width}x{im.height} (sem mexer)")
        return {"tipo": "objeto", "pixel": 1, "camadas": camadas} if camadas else None
    estados = {}
    for arq in sorted(pasta.iterdir()):
        if arq.suffix.lower() not in EXTS:
            continue
        nome = arq.stem.lower().removeprefix(pasta.name.lower() + "_")
        nome = {"acesa": "aceso", "apagada": "apagado"}.get(nome, nome)
        # fundos pintados (opacos): sem tirar fundo nem verde (o escuro da borda é parte da arte)
        estados[nome] = Image.open(arq).convert("RGBA") if pasta.name in OBJETO_OPACO else _sem_verde(remover_fundo(Image.open(arq)))
    if not estados:
        return None
    caixas = [np.where(np.asarray(im)[:, :, 3] > 25) for im in estados.values()]
    x0 = min(c[1].min() for c in caixas); y0 = min(c[0].min() for c in caixas)
    x1 = max(c[1].max() for c in caixas) + 1; y1 = max(c[0].max() for c in caixas) + 1
    alvo = OBJETO_ALTURA.get(pasta.name, 36)
    larg = max(1, round((x1 - x0) * alvo / (y1 - y0)))
    camadas = {}
    for nome, im in estados.items():
        im = pixelizar(im.crop((x0, y0, x1, y1)), larg, alvo, 40)
        saida = DESTINO / chave / f"{nome}.png"
        saida.parent.mkdir(parents=True, exist_ok=True)
        im.save(saida, optimize=True)
        camadas[nome] = f"{chave}/{nome}.png"
        print(f"  {chave}/{nome}: {im.width}x{im.height} pixel")
    return {"tipo": "objeto", "pixel": FUNDO_PIXEL, "camadas": camadas}


def preparar_mapa(pasta: Path) -> dict | None:
    """Mapa do mundo: corta em 16:9 e transforma em pixel art."""
    arqs = [a for a in sorted(pasta.iterdir()) if a.suffix.lower() in EXTS and a.stem.lower() == "mundo"]
    if not arqs:
        return None
    im = Image.open(arqs[0]).convert("RGB")
    w, h = im.size
    if w / h > 16 / 9:
        nw = round(h * 16 / 9); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else:
        nh = round(w * 9 / 16); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = pixelizar(im, *MAPA_TAMANHO, 48)
    saida = DESTINO / "mapa" / "mundo.png"
    saida.parent.mkdir(parents=True, exist_ok=True)
    im.save(saida, optimize=True)
    print(f"  mapa/mundo: {im.width}x{im.height} pixel ({saida.stat().st_size // 1024} KB)")
    return {"tipo": "fundo", "camadas": {"mundo": "mapa/mundo.png"}}


HUD_ALTURA = {"barra": 96, "circulo": 192}   # altura guardada (px reais; o HUD não é pixel art)


def preparar_hud(pasta: Path) -> dict | None:
    """Molduras do HUD (Gemini): a parte magenta (#FF00FF) é onde o jogo desenha o enchimento.
    Ela vira transparente e a posição dela vai para o sprites.json. Não pixeliza (fica nítido)."""
    pecas = {}
    for arq in sorted(pasta.iterdir()):
        if arq.suffix.lower() not in EXTS:
            continue
        nome = arq.stem.lower()
        im = _sem_verde(remover_fundo(Image.open(arq)))
        a = np.asarray(im).astype(np.int32)
        mag = (np.abs(a[:, :, 0] - 255) + a[:, :, 1] + np.abs(a[:, :, 2] - 255) < 200) & (a[:, :, 3] > 0)
        # o magenta perto do verde do fundo é tratado como "parte de dentro" mesmo se escurecido
        ys, xs = np.where(mag)
        if len(xs) == 0:
            if nome.startswith("pergaminho"):   # pergaminho: só tira o fundo e guarda (o texto é do jogo)
                im = cortar(im)
                f = 520 / im.height
                im = im.resize((max(1, round(im.width * f)), 520), Image.LANCZOS)
                saida = DESTINO / "hud" / f"{nome}.png"; saida.parent.mkdir(parents=True, exist_ok=True)
                im.save(saida, optimize=True)
                pecas[nome] = {"img": f"hud/{nome}.png", "w": im.width, "h": im.height}
                print(f"  hud/{nome}: {im.width}x{im.height}")
                continue
            print(f"  aviso: {arq.name} sem magenta; ignorado")
            continue
        circulo = nome.startswith("circulo") or nome.startswith("medalhao")
        b = a.copy()
        if circulo:
            cx, cy = xs.mean(), ys.mean(); r = (xs.max() - xs.min() + ys.max() - ys.min()) / 4
            yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            dentro = (xx - cx) ** 2 + (yy - cy) ** 2 <= (r + 2) ** 2
        else:
            # retângulo do enchimento: usa as linhas/colunas com bastante magenta (ignora respingos)
            cols = np.where(mag.sum(axis=0) > mag.sum(axis=0).max() * .5)[0]
            rows = np.where(mag.sum(axis=1) > mag.sum(axis=1).max() * .5)[0]
            x0, x1, y0, y1 = cols.min(), cols.max() + 1, rows.min(), rows.max() + 1
            m = 6; dentro = np.zeros(mag.shape, bool); dentro[max(0, y0 - m):y1 + m, max(0, x0 - m):x1 + m] = True
        b[:, :, 3] = np.where(dentro, 0, b[:, :, 3])
        # resto de magenta nas bordas do buraco: vira cinza (a moldura não tem roxo nem rosa)
        rosa = (b[:, :, 0] > b[:, :, 1] + 10) & (b[:, :, 2] > b[:, :, 1] + 10)
        for c in (0, 2):
            b[:, :, c] = np.where(rosa, b[:, :, 1], b[:, :, c])
        im = Image.fromarray(b.clip(0, 255).astype(np.uint8), "RGBA")
        # corta a sobra transparente, mas lembra onde ficou a parte de dentro
        al = np.asarray(im)[:, :, 3] > 25
        al = al | dentro
        yy2, xx2 = np.where(al)
        bx0, by0, bx1, by1 = xx2.min(), yy2.min(), xx2.max() + 1, yy2.max() + 1
        im = im.crop((bx0, by0, bx1, by1))
        alvo = HUD_ALTURA["circulo" if circulo else "barra"]
        f = alvo / im.height
        im = im.resize((max(1, round(im.width * f)), alvo), Image.LANCZOS)
        meta = {"w": im.width, "h": im.height}
        if circulo:
            meta.update(cx=round((cx - bx0) * f, 1), cy=round((cy - by0) * f, 1), r=round(r * f, 1))
        else:
            meta.update(ix0=round((x0 - bx0) * f), iy0=round((y0 - by0) * f), ix1=round((x1 - bx0) * f), iy1=round((y1 - by0) * f))
        saida = DESTINO / "hud" / f"{nome}.png"
        saida.parent.mkdir(parents=True, exist_ok=True)
        im.save(saida, optimize=True)
        pecas[nome] = {"img": f"hud/{nome}.png", **meta}
        print(f"  hud/{nome}: {im.width}x{im.height} {meta}")
    return {"tipo": "hud", "pecas": pecas} if pecas else None


def main():
    if not ORIGEM.exists():
        print(f"Nada a fazer: crie {ORIGEM.relative_to(RAIZ)} com as imagens.")
        return
    ajustes_arq = ORIGEM / "ajustes.json"
    ajustes = json.loads(ajustes_arq.read_text(encoding="utf-8")) if ajustes_arq.exists() else {}
    saida: dict = {}
    for grupo in ("herois", "inimigos"):
        for pasta in sorted((ORIGEM / grupo).glob("*/")):
            r = preparar_personagem(grupo, pasta, ajustes)
            if r:
                saida[f"{grupo}/{pasta.name}"] = r
    for pasta in sorted((ORIGEM / "chefes").glob("*/")):
        # chefe animado do PixelLab (2026-11-21, a Vaca): uma pasta de quadros por animação
        anim_dirs = [a for a in sorted(pasta.iterdir()) if a.is_dir() and a.name.lower() in ANIMS]
        r = preparar_pixel("chefes", pasta, ajustes, anim_dirs) if anim_dirs else preparar_partes(pasta)
        if r:
            saida[f"chefes/{pasta.name}"] = r
    for pasta in sorted((ORIGEM / "fundos").glob("*/")):
        r = preparar_fundo(pasta, ajustes)
        if r:
            saida[f"fundos/{pasta.name}"] = r
    for pasta in sorted((ORIGEM / "objetos").glob("*/")):
        r = preparar_objeto(pasta)
        if r:
            saida[f"objetos/{pasta.name}"] = r
    if (ORIGEM / "hud").is_dir():
        r = preparar_hud(ORIGEM / "hud")
        if r:
            saida["hud"] = r
    if (ORIGEM / "mapa").is_dir():
        r = preparar_mapa(ORIGEM / "mapa")
        if r:
            saida["mapa"] = r
    DESTINO.mkdir(parents=True, exist_ok=True)
    # "ver": marca do conteúdo das imagens de cada item. O jogo põe no endereço (?v=), então o
    # navegador baixa a imagem nova quando ela muda (sem isso ele mistura a imagem velha do cache
    # com as medidas novas)
    import hashlib
    for v in saida.values():
        arqs = [v.get("img"), v.get("retrato")] + [pc.get("img") for pc in (v.get("pecas") or {}).values()] + list((v.get("camadas") or {}).values())
        h = hashlib.md5()
        for a in arqs:
            if a and (DESTINO / a).exists():
                h.update((DESTINO / a).read_bytes())
        v["ver"] = h.hexdigest()[:8]
    (DESTINO / "sprites.json").write_text(json.dumps(saida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"sprites.json: {len(saida)} itens ({', '.join(saida) or 'nenhum'})")


if __name__ == "__main__":
    main()
