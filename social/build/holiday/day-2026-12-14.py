from mk import *
D='dec14h'
S=[]
S+=car(f'{D}-e1','xmas-snow',[('sweat0.jpg','center'),('sweat2.jpg','center'),('sweat3.jpg','center'),('sweat1.jpg','center')],
 'Holiday Sale · Pet Space','Ugly sweater<br>season, sorted.','Christmas pet dog sweater','From $15.99 CAD','$33.99','Save $18',
 dict(headline='Cozy knit<br>for your pup.',body='A soft knit holiday sweater for dogs, in festive patterns made for winter walks and family photos.',points=['Santa red, elk, cherry, cactus and white styles.','Sizes S to XL.','Easy-care polyester knit.'],note='Matching sweaters optional, but encouraged.'),
 dict(headline='Find the<br>perfect fit.',steps=["Measure your dog's chest and back length.",'Pick a size from S to XL on the product page.','Slide it on front legs first, then over the back.','Head out for a cozy winter walk.']),
 dict(headline='Big smiles,<br>small price.',points=['From $15.99, down from $33.99.','Keeps them snug on cold Canadian mornings.','A sweet gift for any dog parent.'],note='The cutest guest at every holiday party.'))
S+=car(f'{D}-e2','xmas-ginger',[('pep0.jpg','center'),('pep2.jpg','center'),('pep4.jpg','center'),('pep3.jpg','center')],
 'Holiday Sale · Lip Care','The original<br>candy cane balm.','Peppermint Pouty Lip Balm','From $7.00 CAD',None,None,
 dict(headline='Minty fresh,<br>deeply soft.',body="Lowen's very first flavour, launched in 2010 at a holiday party as \"Candy Cane\".",points=['Cool peppermint with unbeatable lip hydration.','Beeswax, organic canola oil and shea butter.','EWG Verified.'],note='So minty, it gets mistaken for candy.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and time outdoors.','Store it somewhere cool, under 40°C.'],note='4.5 g tube or 10 g paperboard tube.'),
 dict(headline='Stuff every<br>stocking.',points=['Just $7.00 to $10.00 a tube.','The flavour that started it all.','Simple ingredients you can trust.'],note='Pair it with Iced Gingerbread for a festive duo.'))
S+=single(f'{D}-s1.png','xmas-fire','knee0.jpg','center','Holiday Sale · Warm comfort','Warmth for cold days.','Warm Electric Heating Vibrational Knee Pads Massager for Pain relief','$34.99 CAD')
S+=car(f'{D}-e3','xmas-snow',[('cmask1.png','center'),('cmask0.jpg','center'),('cmask2.jpg','center'),('cmask3.jpg','center')],
 'Holiday Sale · Skin Care','Holiday glow<br>in one sheet.','Collagen Hyaluronic Acid Mask','$11.95 CAD',None,None,
 dict(headline='A drink of water<br>for your skin.',body="Viva's top-selling sheet mask, soaked in Pure Hyaluronic Acid Serum.",points=['Plumps, smooths and rejuvenates the skin.','Acts like a sponge that traps moisture in.','Helps stimulate collagen production.'],note='Your pre-party secret.'),
 dict(kicker='How to use',headline='Ten quiet<br>minutes.',steps=['Cleanse and dry your face.','Unfold the mask and line up the eyes and mouth.','Smooth it on and relax.','Remove and pat the extra serum into your skin.'],note='Follow the timing on the pack.'),
 dict(headline='Glow for<br>under $12.',points=['$11.95 CAD per mask.','A spa night at home, no booking needed.','Tuck one into every stocking.'],note='Save this for your next self-care night.'))
S+=single(f'{D}-s2.png','xmas-ginger','heart2.jpg','center','Holiday gift idea','Love, wrapped in gold.','Heartfelt Diamond Embrace Set','$49.00 CAD')
CUP='4pc set Creative Porcelain Ceramic Coffee Cup With Star And Moon Saucer'
S+=car(f'{D}-e4','xmas-gifts',[('cup0.jpg','center'),('cup3.jpg','center'),('cup4.jpg','center'),('cup2.jpg','center')],
 'Holiday Sale · Kitchen','Starry nights,<br>cozy sips.',CUP,'From $44.99 CAD',None,None,
 dict(headline='Magic for<br>your table.',body='Porcelain cups with star and moon saucers and golden spoons.',points=['Each cup holds 120 ml, perfect for espresso or tea.','Comes with matching saucers and golden spoons.','Choose the four-colour mix or a single colour.'],note='Made for holiday dessert tables.'),
 dict(headline='Set the<br>scene.',steps=['Brew your coffee, tea or cocoa.','Pour into the cups and set them on the moon saucers.','Add a cookie on the star.','Serve and watch everyone reach for their phones.']),
 dict(headline='A gift that<br>feels special.',points=['From $44.99 CAD.','Perfect for hosts, newlyweds and tea lovers.','Turns everyday sips into a little ritual.'],note='Wrap it with a box of their favourite tea.'))
WINE='Kitchen Appliances Four In One Dry Battery Rechargeable Red Wine Electric Bottle Opener'
S+=car(f'{D}-e5','xmas-fire',[('wine0.jpg','center'),('wine2.jpg','10% center'),('wine1.jpg','10% center'),('wine4.jpg','10% center')],
 'Holiday Sale · Hosting','Pop, pour,<br>party.',WINE,'From $45.99 CAD','$78.99','Save $33',
 dict(headline='Your whole<br>wine kit.',body='A 4-in-1 wine set for easy holiday hosting.',points=['Electric opener, foil cutter, decanter and vacuum stopper.','Battery or Type-C rechargeable models.','Stainless steel finish in a gift box.'],note='No more wrestling with corks.'),
 dict(headline='Open in<br>seconds.',steps=['Cut the foil with the foil cutter.','Place the opener on the bottle and press.','Pour through the decanter.','Seal leftovers with the vacuum stopper.'],note='Fits bottles up to 35 mm outer diameter.'),
 dict(headline='The host gift<br>they will use.',points=['From $45.99, down from $78.99.','Comes in a colour box, ready to gift.','Makes every holiday dinner feel effortless.'],note='Cheers to the season.'))
S+=single(f'{D}-s3.png','xmas-snow','star2.jpg','center','Holiday gift idea','Wear the starry night.','Bohemian Starry Chain Necklace','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
