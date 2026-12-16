from mk import *
D='dec17h'
S=[]
CL='Christmas Pet Collar Plaid With Green Background Dog Rope Leash Suit'
S+=car(f'{D}-e1','xmas-fire',[('cl0.jpg','center'),('cl1.jpg','center'),('cl8.jpg','center'),('cl3.jpg','center')],
 'Holiday Sale · Pet Space','Tartan walks<br>all season.',CL,'From $22.99 CAD','$34.99','Save $12',
 dict(headline='Match the<br>whole outfit.',body='A red and green Christmas plaid walking set in cloth, sold by the piece or as a set.',points=['Pick a collar, leash, bow or vest.','Set of Four: collar, leash, bow and vest.','Set of Five adds a matching bag.'],note='Sizes XS to XL.'),
 dict(headline='Dress up<br>for the walk.',steps=['Choose a single piece or a full set.','Pick a size from XS to XL.','Clip on the collar or vest, then the leash.','Add the bow for the holiday photo.']),
 dict(headline='Festive,<br>for less.',points=['Bow from $22.99, down from $34.99.','Set of Four from $44.99, down from $68.99.','A ready-made gift for any dog parent.'],note='Every walk becomes a parade.'))
PP='Pumpkin Pie Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('pp0.jpg','center'),('pp3.jpg','center'),('pp2.jpg','center'),('pp1.jpg','center')],
 'Holiday Sale · Lip Care','Pie season,<br>on your lips.',PP,'From $7.00 CAD',None,None,
 dict(headline='Nutmeg and<br>cinnamon warmth.',body="Lowen's EWG Verified lip balm flavoured with nutmeg and cinnamon essential oils.",points=['Beeswax, organic canola oil and fair-trade shea butter.','With vegetable hyaluronic acid and glycerin.','Cruelty free.'],note='Once a fall special, now all year.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and cold winter air.','Store it somewhere cool, under 40°C.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='The easiest<br>stocking stuffer.',points=['$7.00 to $10.00 a tube.','Ingredients you can actually read.','Cozy flavour for every pie lover on your list.'],note='Tuck one in every stocking.'))
S+=single(f'{D}-s1.png','xmas-gifts','hh0.jpg','center','Holiday gift idea','A halo of hearts for her wrist.','Heartfelt Halo Bracelet','$39.00 CAD')
AM='Amaze Cream'
S+=car(f'{D}-e3','xmas-snow',[('am1.jpg','center'),('am4.jpg','center'),('am2.jpg','center'),('am5.jpg','center')],
 'Holiday Sale · Skin Care','Winter skin,<br>amazed.',AM,'$49.95 CAD',None,None,
 dict(headline='Smooth, soft,<br>radiant.',body='A rich 30 ml Viva multi-benefit cream for skin tone, texture and the look of fine lines.',points=['Aloe vera, rosehip oil and lavender.','Alpha lipoic acid and hyaluronic acid.','Doubles as a smoothing makeup primer.'],note='Made for cold, dry months.'),
 dict(kicker='How to use',headline='Morning and<br>night.',steps=['Cleanse and pat your face dry.','Warm a small scoop between your fingertips.','Press and smooth it over face and neck.','In the morning, let it set, then apply makeup.'],note='Save this for your winter routine.'),
 dict(headline='One jar,<br>two jobs.',points=['Moisturizer and primer in one.','Packed with vitamins and antioxidants.','A pretty bamboo-lid jar, ready to gift.'],note='Glowing into the new year.'))
S+=single(f'{D}-s2.png','xmas-gifts','re0.png','center','Holiday Sale · Sips & Pantry','A wild spice for holiday roasts.','Earth + Ember: Wild Ras El-Hanout','$47.00 CAD','$49.00','Save $2')
SW='Smart Watch Bluetooth - Touch Screen - call feature watch'
S+=car(f'{D}-e4','xmas-snow',[('sw3.jpg','center'),('sw2.jpg','center'),('sw1.jpg','center'),('sw4.jpg','center')],
 'Holiday Sale · Digital Health','Take calls<br>from your wrist.',SW,'$65.99 CAD','$93.99','Save $28',
 dict(headline='Smart, sleek,<br>connected.',body='A 1.28 inch IPS colour touch screen watch with Bluetooth calling.',points=['Answer and make calls without your phone.','Tracks health metrics through your day.','In black, silver grey or silver steel band.'],note='Up to 20 days on standby.'),
 dict(headline='Ready in<br>minutes.',steps=['Charge it on the magnetic charger.','Pair it with your phone over Bluetooth.','Pick a watch face and turn on notifications.','Wear it 5 to 7 days per charge.']),
 dict(headline='A gift that<br>looks expensive.',points=['$65.99, down from $93.99.','Zinc alloy case with silicone or steel band.','Charging cable and manual in the box.'],note='Under the tree, on the wrist.'))
WD='Wooden Kitchen Utensils Set Appliances Special Non-stick Set Pure Natural Teak Solid Wood Long Handle Shovel Tools'
S+=car(f'{D}-e5','xmas-fire',[('wd1.jpg','center'),('wd0.jpg','center'),('wd2.jpg','center'),('wd9.jpg','center')],
 'Holiday Sale · Kitchen','Warm wood for<br>holiday cooking.',WD,'$58.99 CAD','$88.99','Save $30',
 dict(headline='Five teak<br>essentials.',body='A handmade 5-piece set in natural teak: scoop, shovel, oil spoon, thin shovel and seasoning spoon.',points=['Gentle on non-stick pans.','Hook holes for easy hanging and drying.','Smooth edges for a comfortable grip.'],note='Dark brown teak, made by hand.'),
 dict(headline='Care for it<br>and it lasts.',steps=['Cook, stir and serve as usual.','Wash by hand, not in the dishwasher.','Dry well with a soft cloth.','Hang it in a cool, airy spot.'],note='Keep it out of the oven and microwave.'),
 dict(headline='The host gift<br>they will use.',points=['$58.99, down from $88.99.','Looks beautiful hanging in any kitchen.','Natural, non-toxic teak.'],note='Made for big family dinners.'))
S+=single(f'{D}-s3.png','xmas-ginger','ts0.jpg','center','Holiday gift idea','Two tones, one twist of shine.','Twist & Shine C-Shape Earrings','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
