from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import sys
font=TTFont("SerifSC.ttf")
instantiateVariableFont(font,{"wght":560},inplace=True)
for rec in font['name'].names:
    label={1:"Procession Serif",2:"Regular",3:"ProcessionSerif 2.003 UI",4:"Procession Serif",6:"ProcessionSerif",16:"Procession Serif",17:"Regular",25:"ProcessionSerif"}.get(rec.nameID)
    if label:
        rec.string=label.encode(rec.getEncoding())
font.save(sys.argv[1])

