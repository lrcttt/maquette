from gen import build
c=dict(k='coin',k2='le-coin-des-gourmands-saint-gobain',name="Le Coin des Gourmands",title='Boucherie, charcuterie, traiteur à Saint-Gobain',
desc="Boucherie Le Coin des Gourmands, 21 rue Luce de Lancival à Saint-Gobain : viandes 100 % origine France, charcuterie, traiteur fait maison.",
t=dict(bg='#f6f3ee',ink='#1c1a17',a='#a5782f',a2='#e0c48a',dk='#141210',ft=('Lora','lora-latin-700-normal','700'),fb=('Work Sans','work-sans')),
photos={'hero':((0,0,1,1),1200,70),'side':((0,0,1,1),800,72),'logo':((0,0,1,1),200,80),'charc':((0,0,1,1),700,70),'buffet':((0,0,1,1),700,70),'saumon':((0,0,1,1),700,70),'traiteur':((0,0,1,1),700,70),'saucisses':((0,0,1,1),700,70),'viande':((0,0,1,1),700,70)},
soc=[('Facebook','FB','https://www.facebook.com/p/Boucherie-le-Coin-des-Gourmands-61585010394435/'),('Instagram','IG','https://www.instagram.com/boucherielecoindesgourmands/')],
kick='Boucherie · Charcuterie · Traiteur',h1="Le Coin des Gourmands",
lead="Viandes 100 % origine France issues d'élevages locaux, charcuterie et traiteur. Le fait maison avant tout.",
tel='03 75 04 01 91',telh='+33375040191',resa='Commander',qui='la boucherie',
tags=['Viandes 100 % origine France','Élevages locaux','Fait maison','Traiteur'],
prodlabel='Produits',prodkick='Fait maison',prodh2='Boucherie & traiteur',prodsub="De la vitrine aux buffets : viandes, charcuterie et préparations maison.",
prods=[('viande','Viandes origine France',''),('saucisses','Saucisses',''),('traiteur','Plats traiteur',''),('charc','Plateaux de charcuterie','Sur commande'),('buffet','Buffets','Sur commande'),('saumon','Plateaux de saumon','Sur commande')],
avish2="Ce qu'en disent les clients",note='5,0',nb='16',
avis=[("Une boucherie exceptionnelle ! On y est toujours accueilli avec le sourire et beaucoup de gentillesse. Les produits sont d'excellente qualité, la viande est fraîche et savoureuse.","Avis Google"),("Très bonne prestation ! Des produits de qualité, copieux et appréciés par l'ensemble des invités. Livraison ponctuelle, très bonne communication.","Avis Google")],
h=None,
addr1='21 rue Luce de Lancival',addr2='02410 Saint-Gobain',mapq='Le+Coin+des+Gourmands+21+Rue+Luce+de+Lancival+02410+Saint-Gobain',
jaune="photos et avis repris de votre fiche Google et de votre page Facebook ; horaires à ajouter ; légendes des photos à confirmer.")
print(build(c))
