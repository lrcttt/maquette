from gen import build
c=dict(k='klein',k2='boucherie-klein-dombasle',name="Boucherie Klein",title='Boucherie, charcuterie, traiteur à Dombasle-sur-Meurthe',
desc="Boucherie Charcuterie Traiteur Klein, 94 rue Gabriel Péri à Dombasle-sur-Meurthe : viandes, charcuterie, plateaux et traiteur.",
t=dict(bg='#f7f4f1',ink='#1e1715',a='#c3172b',a2='#f2b6a0',dk='#1c1414',ft=('Oswald','oswald-latin-700-normal','700'),fb=('DM Sans','dm-sans')),
photos={'hero':((0,0,1,1),1200,70),'side':((0,0,1,1),800,72),'cote':((0,0,1,1),700,70),'broch':((0,0,1,1),700,70),'charc':((0,0,1,1),700,70),'apero':((0,0,1,1),700,70),'brasero':((0,0,1,1),700,70),'camion':((0,0,1,1),700,70)},
soc=[('Facebook','FB','https://www.facebook.com/p/Boucherie-charcuterie-traiteur-KLEIN-100053110936668/')],
kick='Boucherie · Charcuterie · Traiteur',h1="Klein",
lead="Viandes, charcuterie et plats traiteur à Dombasle-sur-Meurthe, avec les conseils de la maison et des plateaux pour vos repas de famille.",
tel='03 83 30 48 33',telh='+33383304833',resa='Commander',qui='la boucherie',
tags=['Boucherie','Charcuterie','Traiteur','Plateaux et repas de famille'],
prodlabel='Produits',prodkick='Au comptoir et sur commande',prodh2='La boucherie',prodsub="Viandes, brochettes, charcuterie et plateaux traiteur, préparés pour vos repas comme pour vos fêtes.",
prods=[('cote','Côtes de bœuf',''),('broch','Brochettes',''),('charc','Plateaux de charcuterie','Sur commande'),('apero','Planches apéritives','Sur commande'),('brasero','Grillades au brasero',''),('camion','La remorque brasero','')],
avish2="Ce qu'en disent les clients",note='4,7',nb='87',
avis=[("Toujours un plaisir de venir acheter ma viande ou des plats traiteurs ! Mr Klein donne de bons conseils ! Très bon rapport qualité prix.","Avis Google"),("La qualité des produits, la présentation soignée et votre professionnalisme ont été unanimement appréciés. Vous avez largement contribué à la réussite des 40 ans de notre fille.","Avis Google")],
h=[None,[('08:30','12:30'),('15:00','19:00')],[('08:30','12:30'),('15:00','19:00')],[('08:30','12:30'),('15:00','19:00')],[('08:30','12:30'),('15:00','19:00')],[('08:30','12:30'),('15:00','17:00')],None],
addr1='94 rue Gabriel Péri',addr2='54110 Dombasle-sur-Meurthe',mapq='Boucherie+Klein+94+Rue+Gabriel+Peri+54110+Dombasle-sur-Meurthe',
jaune="photos, horaires (ceux de votre page Facebook) et avis repris de votre fiche Google et de votre page Facebook ; légendes des photos à confirmer.")
print(build(c))
