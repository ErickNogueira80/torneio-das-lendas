"""Gera uma imagem pela API do Gemini (2026-12-12, Erick).

A chave vem da variável de ambiente GEMINI_API_KEY (usuário do Windows); nunca escrever a chave no repositório.

Uso:
    python -I ferramentas/gerar_imagem_gemini.py --prompt-arquivo p.txt --saida img/sprites/fundos/robin/perto2.jpg
        [--anexo img/sprites/fundos/robin/perto.jpg ...] [--formato 21:9] [--tamanho 2K] [--modelo gemini-3-pro-image]

Continuação de uma faixa (--continuar img_anterior.jpg): o Gemini recebe uma tela do tamanho da anterior com o
último terço dela à esquerda e o resto branco, e pinta só o branco; na volta, o terço da esquerda recebe os pixels
originais (o original some no branco numa faixa de 220 px antes do fim do terço; a volta mistura 160 px antes dela), e a imagem salva começa exatamente onde a anterior termina o seu último terço.
O jogo emenda as duas com `emenda: 1/3` na fase (o terço repetido é idêntico, a emenda não aparece).

O prompt também pode vir de uma seção do 04-prompts-sprites.md: --secao perto2 (o primeiro bloco de código depois
da linha **`perto2`**; com --capitulo 4.22 procura só dentro daquela seção).
"""
import argparse
import base64
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
API = "https://generativelanguage.googleapis.com/v1beta/models/{}:generateContent"


def prompt_da_secao(nome: str, capitulo: str | None) -> str:
    texto = (RAIZ / "04-prompts-sprites.md").read_text(encoding="utf-8")
    if capitulo:
        i = texto.index(f"## {capitulo} ")
        j = texto.find("\n## ", i + 1)
        texto = texto[i:j if j > 0 else None]
    m = re.search(r"\*\*`" + re.escape(nome) + r"`\*\*.*?\n```\n(.*?)\n```", texto, re.S)
    if not m:
        sys.exit(f"prompt de {nome} não encontrado")
    return m.group(1).strip()


def chamar(chave, modelo, partes, formato, tamanho):
    """Uma chamada à API; devolve a primeira imagem (PIL) ou None."""
    corpo = {"contents": [{"parts": partes}],
             "generationConfig": {"responseModalities": ["TEXT", "IMAGE"], "imageConfig": {"aspectRatio": formato, "imageSize": tamanho}}}
    req = urllib.request.Request(API.format(modelo), data=json.dumps(corpo).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    with urllib.request.urlopen(req, timeout=300) as r:
        resp = json.load(r)
    for cand in resp.get("candidates", []):
        for p in cand.get("content", {}).get("parts", []):
            dado = p.get("inline_data") or p.get("inlineData")
            if dado:
                return Image.open(io.BytesIO(base64.b64decode(dado["data"])))
    return None


def emenda_em(im, x0, x1):
    """Procura uma emenda dura (coluna inteira diferente da vizinha) entre x0 e x1; devolve o x ou None."""
    import numpy as np
    a = np.asarray(im.convert("RGB")).astype(float)
    col = np.median(np.abs(a[:, 1:] - a[:, :-1]).mean(-1), axis=0)
    ref = float(np.median(col)) or 1.0
    z = col[x0:x1]
    return x0 + int(z.argmax()) if z.max() > max(8.0, ref * 6) else None


def consertar_emenda(chave, modelo, im, x, meia=380, borda=120):
    """(2026-12-12) Repinta só uma faixa em volta de uma emenda vertical: recorta, o Gemini repinta, volta com bordas suaves."""
    import numpy as np
    W, H = im.size; a0, a1 = max(0, x - meia), min(W, x + meia)
    corte = im.convert("RGB").crop((a0, 0, a1, H))
    buf = io.BytesIO(); corte.save(buf, "JPEG", quality=95)
    txt = ("Create an image. Edit the attached image: there is a visible vertical seam in the middle of it, a hard straight "
           "vertical line where two paintings meet and do not match. Repaint only the area around that seam so the scene "
           "continues naturally across it, with no line and no change of light or color. Keep everything else exactly the "
           "same, in the same place, same style; flat magenta (#FF00FF) areas stay flat magenta. No text. Same size and "
           "aspect ratio as the attached image.")
    novo = chamar(chave, modelo, [{"text": txt}, {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode()}}], "9:16", "2K")
    if novo is None:
        return im
    g = np.asarray(novo.convert("RGB").resize(corte.size, Image.LANCZOS)).astype(float); o = np.asarray(corte).astype(float)
    n = corte.size[0]; xs = np.arange(n)
    m = np.clip(np.minimum(xs, n - 1 - xs) / borda, 0, 1)[None, :, None]   # 0 nas bordas (original), 1 no meio (repintado)
    out = im.convert("RGB").copy(); out.paste(Image.fromarray((o * (1 - m) + g * m).round().astype(np.uint8)), (a0, 0))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompt")
    ap.add_argument("--prompt-arquivo")
    ap.add_argument("--secao")
    ap.add_argument("--capitulo")
    ap.add_argument("--anexo", action="append", default=[])
    ap.add_argument("--saida", required=True)
    ap.add_argument("--formato", default="21:9")
    ap.add_argument("--tamanho", default="2K")
    ap.add_argument("--modelo", default="gemini-3-pro-image")
    ap.add_argument("--continuar")
    ap.add_argument("--bruta")
    ap.add_argument("--consertar", type=int, help="só conserta uma emenda vertical em x (px da imagem de --saida)")
    ap.add_argument("--estilo", help="imagem de referência de cor e estilo (vai como segundo anexo)")
    ap.add_argument("--fade", type=int, default=220)
    ap.add_argument("--fracao", type=float, default=1 / 3)
    a = ap.parse_args()

    chave = os.environ.get("GEMINI_API_KEY")
    if not chave:
        sys.exit("falta a variável GEMINI_API_KEY")
    if a.consertar is not None:   # conserta a emenda de uma imagem já salva
        im = Image.open(a.saida); im = consertar_emenda(chave, a.modelo, im, a.consertar)
        im.save(a.saida, "JPEG", quality=95) if a.saida.lower().endswith((".jpg", ".jpeg")) else im.save(a.saida)
        print(f"{a.saida}: emenda em {a.consertar} consertada"); return
    prompt = a.prompt or (Path(a.prompt_arquivo).read_text(encoding="utf-8") if a.prompt_arquivo else None) \
        or (prompt_da_secao(a.secao, a.capitulo) if a.secao else None)
    if not prompt:
        sys.exit("dê --prompt, --prompt-arquivo ou --secao")

    partes = [{"text": prompt}]
    base = None
    if a.continuar:   # tela com o último terço da anterior à esquerda e o resto branco
        ant = Image.open(a.continuar).convert("RGB"); W, H = ant.size; f = round(W * a.fracao)
        base = Image.new("RGB", (W, H), "white"); base.paste(ant.crop((W - f, 0, W, H)), (0, 0))
        # (2026-12-12) a parte original some aos poucos no branco (faixa de a.fade px): o Gemini pinta por cima da
        # transição, e a emenda dele não fica numa linha reta
        import numpy as np
        o = np.asarray(base).astype(np.float32); m = np.clip((f - np.arange(W)) / a.fade, 0, 1)[None, :, None]
        envio = Image.fromarray((o * m + 255 * (1 - m)).round().astype(np.uint8))
        buf = io.BytesIO(); envio.save(buf, "JPEG", quality=95)
        partes.append({"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode()}})
    if a.estilo:
        partes[0]["text"] += ("\nThe SECOND attached image is only a reference for the colors, the golden light, the amount of"
                              " moss and the painting style: match it, but do not copy its content.")
        a.anexo.insert(0, a.estilo)
    for arq in a.anexo:
        im = Image.open(arq).convert("RGB")
        buf = io.BytesIO(); im.save(buf, "JPEG", quality=95)
        partes.append({"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(buf.getvalue()).decode()}})
    corpo = {"contents": [{"parts": partes}],
             "generationConfig": {"responseModalities": ["TEXT", "IMAGE"],
                                  "imageConfig": {"aspectRatio": a.formato, "imageSize": a.tamanho}}}
    req = urllib.request.Request(API.format(a.modelo), data=json.dumps(corpo).encode(),
                                 headers={"Content-Type": "application/json", "x-goog-api-key": chave})
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            resp = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"erro {e.code}: {e.read().decode(errors='replace')[:800]}")

    for cand in resp.get("candidates", []):
        for p in cand.get("content", {}).get("parts", []):
            dado = p.get("inline_data") or p.get("inlineData")
            if dado:
                im = Image.open(io.BytesIO(base64.b64decode(dado["data"])))
                if base is not None and a.bruta:   # a imagem como o Gemini devolveu (para comparar)
                    im.save(a.bruta)
                if base is not None:   # recoloca os pixels originais no terço da esquerda, com transição de 60 px
                    import numpy as np
                    W, H = base.size; f = round(W * a.fracao) - a.fade; t = 160
                    g = np.asarray(im.convert("RGB").resize((W, H), Image.LANCZOS)).astype(np.float32)
                    o = np.asarray(base).astype(np.float32)
                    m = np.clip((f - np.arange(W)) / t, 0, 1)[None, :, None]
                    im = Image.fromarray((o * m + g * (1 - m)).round().astype(np.uint8))
                if base is not None:   # (2026-12-12) às vezes o Gemini deixa uma emenda dura no fim do terço copiado
                    W0 = base.size[0]; xe = emenda_em(im, round(W0 * a.fracao) - 60, round(W0 * a.fracao) + 60)
                    if xe is not None:
                        print(f"emenda em {xe}: consertando"); im = consertar_emenda(chave, a.modelo, im, xe)
                saida = Path(a.saida); saida.parent.mkdir(parents=True, exist_ok=True)
                if saida.suffix.lower() in (".jpg", ".jpeg"):
                    im.convert("RGB").save(saida, "JPEG", quality=95)
                else:
                    im.save(saida)
                print(f"{saida}: {im.size[0]}x{im.size[1]}")
                return
            if p.get("text"):
                print("texto:", p["text"][:300])
    sys.exit("sem imagem na resposta: " + json.dumps(resp)[:800])


if __name__ == "__main__":
    main()
