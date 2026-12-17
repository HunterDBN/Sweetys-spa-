from mk import *
D='dec18h'
S=[]
LW='Lambswool Thickened Pocketable New Winter Linen Sleeping Bag Cat Nest'
S+=car(f'{D}-e1','xmas-fire',[('lw2.jpg','center'),('lw4.jpg','center'),('lw0.jpg','center'),('lw6.jpg','center')],
 'Holiday Sale · Pet Space','A sleeping bag<br>for the cat.',LW,'From $22.99 CAD','$47.99','Save $25',
 dict(headline='Snug as a bug<br>all winter.',body='A thickened lambswool-lined sleeping bag nest your pet can crawl inside and curl up in.',points=['Soft cloth outside, fluffy lambswool inside.','55 x 45 cm, about 360 g.','Blue rabbit, pink deer, yellow bear, green fish or avocado.'],note='Made for cold winter nights.'),
 dict(headline='Cozy in<br>seconds.',steps=['Pick your favourite print.','Lay it flat in a warm, quiet corner.','Fold back the lambswool cuff as an entrance.','Let your pet burrow in and nap.']),
 dict(headline='Warmth for<br>under $25.',points=['From $22.99, down from $47.99.','Pocketable, so it moves from room to room.','A sweet stocking gift for any cat lover.'],note='Their new favourite hiding spot.'))
IB='Ice Ice Baby Vanilla Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('ib4.jpg','center'),('ib0.jpg','center'),('ib3.jpg','center'),('ib2.jpg','center')],
 'Holiday Sale · Lip Care','Ice, ice,<br>vanilla.',IB,'From $7.00 CAD',None,None,
 dict(headline='Soft vanilla,<br>smooth lips.',body="Lowen's EWG Verified balm, their trusted country formula with a delicate touch of vanilla.",points=['Beeswax and organic cold pressed canola oil.','Fair-trade shea butter and vegetable hyaluronic acid.','Cruelty free.'],note='A comeback flavour from the cassette days.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and in cold air.','Keep it under 40°C so it stays firm.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='Small price,<br>big smile.',points=['$7.00 to $10.00 a tube.','Ingredients you can actually read.','A stocking stuffer for every friend.'],note='Buy one, keep one.'))
S+=single(f'{D}-s1.png','xmas-gifts','dh2.jpg','center','Holiday gift idea','A little heart that says it all.','Diamond Edge Heart Pendant Necklace','$39.00 CAD')
SN='Snoring Relief Stick – Intelligent Laryngeal Massage Instrument'
S+=car(f'{D}-e3','xmas-snow',[('sn1.jpg','center'),('sn4.jpg','center'),('sn16.jpg','center'),('sn2.jpg','center')],
 'Holiday Sale · Digital Health','Quieter nights<br>for two.',SN,'$45.99 CAD','$71.99','Save $26',
 dict(headline='Gentle pulses,<br>calmer sleep.',body='A small device that sits on a gel patch under your chin and gives gentle laryngeal massage while you sleep.',points=['Full charge in about 1 hour.','Up to 10 hours of use per charge.','Comes with charging case, cable and 10 patches.']),
 dict(kicker='How to use',headline='Set it up<br>at bedtime.',steps=['Shave any stubble on chin and throat.','Place the gel patch, groove toward your throat.','Press with your palm for 30 seconds.','Turn it on and attach it to the patch.'],note='Save this for bedtime.'),
 dict(headline='A gift for<br>both of you.',points=['$45.99, down from $71.99.','Rechargeable, no cords at night.','Refill patches sold in packs.'],note='Sleep well into the new year.'))
S+=single(f'{D}-s2.png','xmas-fire','ms0.jpg','center','Holiday Sale · Sips & Pantry','Smoky, warm, wild-harvested.','Mountain Spice Shaker','$24.00 CAD')
SD='Smart Sensor Wall-mounted Soap Dispenser Infrared Induction'
S+=car(f'{D}-e4','xmas-snow',[('sd3.jpg','center'),('sd1.jpg','center'),('sd2.jpg','center'),('sd5.jpg','center')],
 'Holiday Sale · Bath Rituals','Hands-free foam<br>for every guest.',SD,'$45.99 CAD','$75.99','Save $30',
 dict(headline='Touch-free,<br>always tidy.',body='A wall-mounted dispenser that senses your hand and releases bubbly foam soap in 0.25 seconds.',points=['No touching, so fewer germs are shared.','Screen shows gear, power and temperature.','1200 mAh battery, recharged by USB.'],note='In blue or white.'),
 dict(headline='Up in<br>minutes.',steps=['Charge it with the included cable.','Mount it on the wall, saving counter space.','Fill it with liquid soap using the funnel.','Hold your hand under it for foam.']),
 dict(headline='Ready for<br>holiday guests.',points=['$45.99, down from $75.99.','Works in the bathroom or the kitchen.','Looks clean and modern on any wall.'],note='Little upgrades, happy home.'))
KS='Kitchen Spoon Cup Baking Tools Measure Accessories'
S+=car(f'{D}-e5','xmas-ginger',[('ks13.jpg','center'),('ks1.jpg','center'),('ks3.jpg','center'),('ks2.jpg','center')],
 'Holiday Sale · Kitchen','Cookie season<br>starts here.',KS,'From $10.99 CAD','$16.99','Save $6',
 dict(headline='One spoon,<br>every measure.',body='Adjustable measuring spoons that slide from 1/2 tsp to 9 tbsp, so one tool replaces a drawer of them.',points=['Measures 5 to 130 ml and 0.25 to 4 oz.','Food-grade, BPA-free material.','Magnets let the spoons nest and stick.'],note='Small, large or sets, in orange or blue.'),
 dict(headline='Slide, scoop,<br>bake.',steps=['Slide the marker to the amount you need.','Scoop flour, sugar or spices.','Level it off and pour it in.','Hang it by the hole or stick it on the fridge.']),
 dict(headline='The baker gift<br>under $11.',points=['From $10.99, down from $16.99.','Less clutter, fewer dishes.','Perfect for holiday cookie swaps.'],note='Bake more, wash less.'))
S+=single(f'{D}-s3.png','xmas-gifts','sp2.jpg','center','Holiday gift idea','A little sunshine for her wrist.','Sunlit Pearl Bracelet','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
