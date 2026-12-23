from mk import *
D='dec24h'
S=[]
LM='Silicone Pet Licking Mat Cat Dog Lick Mat'
S+=car(f'{D}-e1','xmas-gifts',[('lm0.jpg','center bottom'),('lm1.jpg','center'),('lm2.jpg','center'),('lm5.jpg','center')],
 'Holiday Gifts · Pet Space','A Christmas treat<br>that lasts longer.',LM,'From $41.99 CAD',None,None,
 dict(headline='Slow licks,<br>calm pets.',body='A silicone mat with four textured sections that turns treats and meals into a soothing activity.',points=['Made for cats and dogs alike.','Encourages slower, happier eating.','Holds kibble, wet food or soft treats.'],note='Seven colours, two sizes.'),
 dict(headline='Treat time in<br>four steps.',steps=['Pick small (about 21 cm) or large (30 cm).','Spread pet-safe wet food or add kibble.','Set it on a flat floor and let them explore.','Wash and dry it after each use.'],note='Stay close while they enjoy it.'),
 dict(headline='A gift that<br>keeps them busy.',points=['From $41.99 for the small size.','Four textures on one mat.','Something to do while you host.'],note='Because they are family too.'))
WB='Multifunctional Kitchen Creative Household Rotating Washing Basket'
S+=car(f'{D}-e2','xmas-ginger',[('wb1.jpg','center'),('wb2.jpg','68% center'),('wb3.jpg','68% center'),('wb4.jpg','68% center')],
 'Holiday Sale · Kitchen','Holiday prep,<br>all in one bowl.',WB,'$85.99 CAD','$122.99','Save $37',
 dict(headline='Wash, drain,<br>slice, shred.',body='A 4-in-1 colander set with a rotating basket and three blades that store in the lid.',points=['Tilts to drain while food stays put.','Slicing, coarse and fine shred blades.','Stainless steel strainer basket.'],note='Pink, green, blue or beige.'),
 dict(headline='Dinner prep,<br>simplified.',steps=['Rinse your veggies in the basket.','Rotate the basket to drain the water.','Fit a blade in the lid, then slice or shred.','Take it apart to clean and store.'],note='Mind your fingers near the blades.'),
 dict(headline='One tool,<br>less clutter.',points=['$85.99, down from $122.99.','Replaces a colander, bowl and grater.','Pretty enough to leave on the counter.'],note='More time at the table.'))
S+=single(f'{D}-s1.png','xmas-fire','cr2.jpg','center','Holiday gift idea','A little red, a little pearl, all Christmas.','Crimson Pearl Harmony Earrings','$39.00 CAD')
SH='4 in 1 Painless Women Electric Hair Shaver trimmer for women'
S+=car(f'{D}-e3','xmas-snow',[('sh10.jpg','center'),('sh10.jpg','20% center'),('sh3.jpg','center'),('sh10.jpg','75% center')],
 'Holiday Glow · Beauty Gadget','Party-smooth skin<br>in minutes.',SH,'$33.99 CAD',None,None,
 dict(headline='Four heads,<br>one handle.',body='A rechargeable grooming kit for body, face, brows and nose, with gentle stainless steel blades.',points=['Floating foil head glides over curves.','Up to 45 minutes on one charge.','Use it dry or with shaving foam.'],note='Light in the hand at 66 g.'),
 dict(headline='How to use it,<br>step by step.',steps=['Charge it by USB for about 5 hours.','Twist on the head you need.','Glide gently over clean skin.','Twist off the head, brush and rinse it.'],note='Rinse the heads only, not the handle.'),
 dict(headline='A whole kit<br>for $33.99.',points=['Four attachments, one small device.','Guide comb and mini brush included.','Slim enough for a travel bag.'],note='A little time that is just yours.'))
S+=single(f'{D}-s2.png','xmas-snow','lf2.jpg','center','Holiday gift idea','A golden wreath for your ears.','Leaf Embrace Earrings','$39.00 CAD')
WA="Smart Watch AK59 Waterproof Men's Quartz Watch"
S+=car(f'{D}-e4','xmas-fire',[('wa6.jpg','center'),('wa3.jpg','center'),('wa5.jpg','center'),('wa4.jpg','center')],
 'Holiday Sale · Digital Health','Classic looks,<br>smart inside.',WA,'From $77.99 CAD','$111.99','Save $34',
 dict(headline='A bright screen,<br>a bold build.',body='A rugged smart watch with a 1.43 inch AMOLED full touch display in a metal case.',points=['Sharp 466 x 466 resolution.','Bluetooth 5.3 one click connection.','IP67 water resistance for daily life.'],note='Steel or silicone band.'),
 dict(headline='Set up<br>in minutes.',steps=['Charge it with the included cable.','Turn on Bluetooth on your phone.','Follow the manual to pair the watch.','Pick the look that suits your day.'],note='Manual and cable are in the box.'),
 dict(headline='A lot of watch<br>for the price.',points=['From $77.99, down from $111.99.','Black, silver or gold finishes.','Dressy in steel, sporty in silicone.'],note='For the one who is hard to shop for.'))
for x in S[-4:-1]: x.pop('was',None)  # keep the price pill inside its small card
EL='Dried Wild Elderberries'
S+=car(f'{D}-e5','xmas-ginger',[('el1.jpg','center'),('el2.jpg','center'),('el0.jpg','center'),('el3.jpg','center')],
 'Holiday Pantry · Sips','Wild berries for<br>slow winter days.',EL,'From $14.00 CAD',None,None,
 dict(headline='Just berries.<br>Nothing else.',body='Wild elderberries, ethically hand-harvested in a pristine mountain environment, then dried.',points=['One simple ingredient.','Deep, dark colour and berry flavour.','Ready for your own recipes.'],note='Packs of 30 g, 90 g or 180 g.'),
 dict(headline='Simmer up<br>something cozy.',steps=['Add the dried berries to a pot of water.','Bring to a boil, then simmer well.','Strain out the berries.','Stir in honey and a cinnamon stick.'],note='Always cook elderberries before enjoying.'),
 dict(headline='A small gift<br>with a story.',points=['From $14 for a 30 g pack.','Mindfully hand-harvested.','Lovely beside a favourite mug.'],note='Make a recipe that is all yours.'))
S+=single(f'{D}-s3.png','xmas-gifts','bg2.jpg','center','Holiday gift idea','One bold cuff, and you are ready.','Radiant Harmony Open Bangle','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
