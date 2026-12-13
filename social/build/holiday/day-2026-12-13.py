from mk import *
D='dec13h'
S=[]
S+=car(f'{D}-e1','xmas-fire',[('santa0.jpg','center'),('santa5.jpg','center'),('santa3.jpg','center'),('santa6.jpg','center')],
 'Holiday Sale · Pet Space','Santa\'s riding<br>shotgun.','Dog Christmas Clothes Santa Claus Riding Deer','From $46.99 CAD','$80.99','Save $34',
 dict(headline='Instant<br>holiday magic.',body="A plush red costume that makes your dog look like they're giving Santa a reindeer ride.",points=["Soft acrylic fabric that's gentle on pet skin.","Adjustable chest strap for a snug, comfy fit.","Sizes S to 2XL in four red styles."],note='The Christmas card photo, solved.'),
 dict(headline='Dress them<br>in seconds.',steps=["Measure your dog's back length and chest.","Pick the size: S fits a 26 cm back, XL a 49 cm back.","Slip it on and fasten the adjustable strap.","Cue the treats and snap the photos."],note='Full size chart on the product page.'),
 dict(headline='Worth every<br>"aww".',points=["Now from $46.99, down from $80.99.","Festive photos for cards, posts and family visits.","A fun gift for every dog lover on your list."],note='Your dog, the star of Christmas morning.'))
S+=car(f'{D}-e2','xmas-ginger',[('ging0.jpg','center'),('ging3.jpg','center'),('ging2.jpg','center'),('ging4.jpg','center')],
 'Holiday Sale · Lip Care','Gingerbread,<br>but for your lips.','Iced Gingerbread Lip Balm','From $7.00 CAD',None,None,
 dict(headline='Festive flavour,<br>real care.',body='A naturally flavoured lip balm made with real ginger essential oil and a cool hint of menthol.',points=['Soothes and hydrates dry, chapped winter lips.','Beeswax, organic shea butter and vegetable hyaluronic acid.','Cruelty free.'],note='Warm, spicy and a little tingly.'),
 dict(headline='Swipe on,<br>smile on.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply through the day, especially outdoors.','Store it somewhere cool, under 40°C.'],note='Choose a 4.5 g tube or a 10 g paperboard tube.'),
 dict(headline='The perfect<br>stocking stuffer.',points=['Just $7.00 to $10.00 a tube.',"A holiday flavour you'll reach for all winter.",'Simple ingredients you can actually read.'],note='Buy one to keep and one to gift.'))
MUG='Electric Coffee Mug USB Rechargeable Automatic Magnetic Cup IP67 Waterproof Food-Safe Stainless Steel For Juice Tea Milksha Kitchen Gadgets'
S+=car(f'{D}-e3','xmas-gifts',[('mug0.jpg','center'),('mug3.jpg','center'),('mug2.jpg','center'),('mug1.jpg','center')],
 'Holiday Sale · Kitchen','It stirs.<br>You sip.',MUG,'$27.99 CAD','$41.99','Save $14',
 dict(headline='Your cocoa,<br>stirred for you.',body='A rechargeable stainless steel mug with a built-in magnetic stirrer.',points=['Holds 380 ml (13 oz).','Temperature display right on the mug.','IP67 waterproof, so it rinses clean.'],note='Cocoa, lattes and shakes, sorted.'),
 dict(headline='Pour, press,<br>enjoy.',steps=['Charge it by USB before first use.','Pour in your drink and add your mix-ins.','Switch on the auto stir and let it spin.','Rinse it under the tap when you are done.']),
 dict(headline='A gift they<br>use daily.',points=['Now $27.99, down from $41.99.','No spoon, no clumps on busy mornings.','Made for commuters, travellers and coffee lovers.'],note='Wrap it with a bag of their favourite beans.'))
S+=car(f'{D}-e4','xmas-fire',[('choc0.png','center'),('choc2.jpg','center'),('choc3.png','center'),('choc0.png','30% center')],
 'Holiday Sale · Sips','Cocoa with<br>a little kick.','Spicy Organic Elderberry Hot Chocolate- 250 grams','From $25.00 CAD',None,None,
 dict(headline='Sweet, spicy,<br>everything nice.',body='Organic cocoa and wild elderberry warmed up with cinnamon, cloves, chili and cayenne.',points=['2 grams of elderberry in every serving.','Each 250 g bag makes over a gallon.','Organic ingredients, finished with Dead Sea salt.'],note='Your new snow day ritual.'),
 dict(kicker='How to make it',headline='Mug, whisk,<br>cozy.',steps=['Heat a mug of milk or water.','Stir in a few spoonfuls of the mix.','Whisk until smooth and frothy.','Top with marshmallows or whipped cream.'],note='Add more or less mix to taste.'),
 dict(headline='Made for<br>gatherings.',points=['One bag serves the whole family.','Try the 3 pack or the spicy and classic variety pack.','A cozy gift for the cocoa lover on your list.'],note='Save this for your next snow day.'))
S+=single(f'{D}-s1.png','xmas-ginger','bow2.jpg','center','Holiday gift idea','Tied with a bow.','Charming Bow Pendant Necklace','$39.00 CAD')
S+=car(f'{D}-e5','xmas-snow',[('eye3.png','center'),('eye0.png','center'),('eye6.png','center'),('eye4.png','center')],
 'Holiday Sale · Skin Care','Wake up your<br>tired eyes.','Hydrating Eye Mask','From $9.95 CAD',None,None,
 dict(headline='Rested eyes<br>on repeat.',body='Under-eye patches that hydrate, plump and refresh the delicate skin around your eyes.',points=['Help reduce the look of puffiness and dark circles.',"Reinforce the skin's moisture barrier.",'Made for all skin types, including sensitive.'],note='Holiday party prep in minutes.'),
 dict(headline='Peel, place,<br>relax.',steps=['Start with a clean, dry face.','Peel a pair and place them under your eyes.','Relax while they hydrate.','Remove and pat in what is left.'],note='Choose 1 pair or a 5 pair pack.'),
 dict(headline='Self-care<br>counts as a gift.',points=['From $9.95 for a single pair.','A spa moment at home after late holiday nights.','An easy stocking stuffer for anyone.'],note='Treat yourself, then treat them.'))
RING='Smart Heart Rate Blood Oxygen Sleep Analysis Detection Ring Waterproof Multifunctional Ring'
S+=car(f'{D}-e6','xmas-gifts',[('ring6.jpg','center'),('ring1.jpg','center'),('ring0.jpg','center'),('ring7.jpg','center')],
 'Holiday Sale · Digital Health','Your health,<br>in a ring.',RING,'From $164.99 CAD','$219.99','Save $55',
 dict(headline='Tracks you,<br>day and night.',body='A waterproof smart ring that keeps an eye on your body around the clock.',points=['Heart rate, blood oxygen, blood pressure and HRV.','Sleep analysis, including sleep body temperature.','Black, gold or silver, sizes 6 to 13.'],note='Bluetooth 5.1 with a companion app.'),
 dict(headline='Set up in<br>minutes.',steps=['Choose your colour and ring size.','Charge it on the magnetic dock in about 1 hour.','Pair it with the app over Bluetooth.','Wear it day and night to see your trends.'],note='4 to 6 days of use per charge.'),
 dict(headline='The gift that<br>keeps caring.',points=['Now from $164.99, down from $219.99.','Arrives in gift packaging with its charging dock.','Up to 15 days on standby.'],note='Small ring, big insight.'))
S+=single(f'{D}-s2.png','xmas-snow','pearl2.jpg','center','Holiday gift idea','Sparkle for the season.','Radiant Pearl & Diamond Harmony Set','$49.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
