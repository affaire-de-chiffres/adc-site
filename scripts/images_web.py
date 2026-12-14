"""Copies WebP allégées des images chargées par l'accueil (vitesse mobile).

Les PNG d'origine restent dans le dépôt (logos haute résolution, balisage
schema.org). Relancer après avoir remplacé une image source :
    python3 scripts/images_web.py
"""
from pathlib import Path
from PIL import Image

RACINE = Path(__file__).resolve().parent.parent / "images"
# (fichier source, largeur maximale en pixels : environ 3 fois l'affichage)
IMAGES = [
    ("Logo_Rectangle_blanc_v1.png", 480),
    ("Logo_Rectangle_transparent_EN_v1.png", 480),
    ("Carrousel/QuickBooks-greyscale.png", 480),
    ("Carrousel/Xero-greyscale.png", 360),
    ("Carrousel/ramp.png", 480),
    ("Carrousel/Acomba-greyscale.png", 400),
]

for nom, largeur in IMAGES:
    source = RACINE / nom
    image = Image.open(source)
    if image.width > largeur:
        image = image.resize((largeur, round(image.height * largeur / image.width)), Image.LANCZOS)
    cible = source.with_suffix(".webp")
    image.save(cible, "WEBP", quality=88, method=6)
    print(f"{cible.relative_to(RACINE.parent)} : {source.stat().st_size // 1024} Ko -> {cible.stat().st_size // 1024} Ko")
