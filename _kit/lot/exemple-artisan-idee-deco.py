from gen import build
H=[('08:00','19:00')]
c=dict(k='ideedeco',k2='idee-deco-la-quinte',name="Idée Déco",title='Peinture en bâtiment à La Quinte (Sarthe)',
desc="Idée Déco, peinture en bâtiment à La Quinte (Sarthe) : peinture intérieure, décoration, lasure. Devis sur demande.",
t=dict(bg='#f7f3ee',ink='#2a1c17',a='#c8502f',a2='#f3c9a5',dk='#231915',ft=('Fraunces','fraunces-latin-700-normal','700'),fb=('Figtree','figtree')),
photos={k:((0,0,1,1),1200 if k=='hero' else 800 if k=='side' else 200 if k=='logo' else 700,72) for k in ['hero','side','logo','r1','r2','r3','r4','r5','r6']},
soc=[('Facebook','FB','https://www.facebook.com/p/ID%C3%89E-D%C3%89CO-Sarthe-100073045176633/')],
kick='Peinture en bâtiment · La Quinte · Sarthe',h1="Idée Déco",
lead="Peinture intérieure, décoration et lasure, par une équipe sérieuse et à l'écoute, saluée par ses clients pour ses conseils et la qualité du travail.",
tel='06 70 12 87 10',telh='+33670128710',resa='Demander un devis',qui="l'entreprise",
tags=['Peinture intérieure','Décoration','Ponçage et lasure','Devis sur demande'],
prodlabel='Réalisations',prodkick='Chantiers',prodh2='Nos réalisations',prodsub="Quelques chantiers en photos.",
prods=[('r1','Cuisine',''),('r2','Décor mural',''),('r3','Pièce sous combles',''),('r4','Cuisine ouverte',''),('r5','Combles',''),('r6','Rénovation en cours','')],
avish2="Ce qu'en disent les clients",note='5,0',nb='22',
avis=[("Entreprise sérieuse, travail de qualité géré par une équipe féminine très professionnelle, à l'écoute et respectueuse.","Avis Google"),("Une entreprise sérieuse, avec un bon rapport qualité-prix et un vrai suivi. Nous recommandons vivement Idée Déco.","Avis Google")],
h=[H,H,H,H,H,None,None],infok='Contact',infoh2='Horaires & contact',mbmap='Plan',
addr1='20 route des Grands Bois',addr2='72550 La Quinte',mapq='Idee+Deco+20+Route+des+Grands+Bois+72550+La+Quinte',
jaune="photos, horaires et avis repris de votre fiche Google et de votre page Facebook ; légendes des photos, liste des prestations et zone d'intervention à confirmer.")
print(build(c))
