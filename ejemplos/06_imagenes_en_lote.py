"""
Imágenes en lote · fragmento ilustrativo y simplificado.
Idea: dejar todas las fotos del catálogo con el mismo criterio
(fondo blanco, cuadradas, WebP) sin tocarlas una por una.
"""
from pathlib import Path
from PIL import Image

def cuadrada_fondo_blanco(img, lado=1200, margen=0.06):
    img = img.convert("RGBA")
    caja = img.getbbox()                      # recorta el borde vacío hasta el producto
    if caja:
        img = img.crop(caja)
    util = int(lado * (1 - 2 * margen))
    img.thumbnail((util, util))               # escala sin deformar
    lienzo = Image.new("RGB", (lado, lado), "white")
    lienzo.paste(img, ((lado - img.width) // 2, (lado - img.height) // 2), img)
    return lienzo

def procesar(carpeta_in, carpeta_out, quitar_fondo=False):
    Path(carpeta_out).mkdir(exist_ok=True)
    for ruta in Path(carpeta_in).glob("*.[jp][pn]g"):
        img = Image.open(ruta)
        if quitar_fondo:                       # opcional: requiere `pip install rembg`
            from rembg import remove
            img = remove(img)
        cuadrada_fondo_blanco(img).save(Path(carpeta_out) / (ruta.stem + ".webp"), "WEBP", quality=85)

if __name__ == "__main__":
    procesar("fotos", "fotos_listas")
