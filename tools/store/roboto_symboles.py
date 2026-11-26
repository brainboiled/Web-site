"""Roboto complétée des symboles ★ ☆ ✓ (pris dans DejaVu Sans), pour les captures en test Flutter.

Le test Flutter n'a pas le repli de polices d'un vrai téléphone : un symbole absent de Roboto
s'affiche en carré vide. Usage : python3 roboto_symboles.py <dossier material_fonts> <sortie>
"""
import sys
from fontTools import subset
from fontTools.merge import Merger
from fontTools.ttLib import TTFont

src, out = sys.argv[1], sys.argv[2]
o = subset.Options(); o.layout_features = ['*']; o.name_IDs = ['*']; o.notdef_outline = True; o.glyph_names = True
s = subset.Subsetter(o)
f = TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf')
s.populate(unicodes=[0x2605, 0x2606, 0x2713]); s.subset(f); f.save(f'{out}/sym.ttf')
for w in ['Regular', 'Medium', 'Bold']:
    Merger().merge([f'{src}/Roboto-{w}.ttf', f'{out}/sym.ttf']).save(f'{out}/Roboto-{w}.ttf')
