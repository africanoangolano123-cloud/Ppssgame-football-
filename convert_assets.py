# Converte as imagens PNG para o formato cru que a PSP le (RGBA, 512x272)
# e gera ICON0.PNG e PIC1.PNG (icone e fundo no menu da PSP).
import os, sys
from PIL import Image

NOMES = ["capa", "capa_loading", "menu", "selecao_animes", "start"]

os.makedirs("assets", exist_ok=True)
for n in NOMES:
    p = n + ".png"
    if not os.path.exists(p):
        sys.exit("Falta a imagem: " + p)
    im = Image.open(p).convert("RGBA")
    if im.size != (480, 272):
        im = im.resize((480, 272), Image.LANCZOS)
    tela = Image.new("RGBA", (512, 272), (0, 0, 0, 255))
    tela.paste(im, (0, 0))
    with open("assets/%s.raw" % n, "wb") as f:
        f.write(tela.tobytes())
    print("ok", n)

capa = Image.open("capa.png").convert("RGB")
capa.resize((144, 80), Image.LANCZOS).save("ICON0.PNG")
capa.resize((480, 272), Image.LANCZOS).save("PIC1.PNG")
print("ICON0.PNG e PIC1.PNG criados")
