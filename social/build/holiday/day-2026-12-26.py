from mk import *
D='dec26h'
S=[]
HN='Soft Padded Harness Reflective and Adjustable Pet Vest'
S+=car(f'{D}-e1','xmas-snow',[('hn2.jpg','center'),('hn1.jpg','center'),('hn5.jpg','center'),('hn4.jpg','center')],
 'Holiday Sale · Pet Space','Winter walks,<br>made comfier.',HN,'From $20.99 CAD','$27.99','Save $7',
 dict(headline='Soft on them,<br>easy on you.',body='A padded nylon vest harness with a no-pull design and reflective details for darker walks.',points=['Reflective for night visibility.','Adjustable straps for a custom fit.','Soft padding for all-day comfort.'],note='Sizes S to XL.'),
 dict(headline='Ready to walk<br>in four steps.',steps=['Loosen the straps all the way.','Slip the vest over the head.','Click the side buckles closed.','Adjust to a snug fit and clip the leash.'],note='Between two sizes? Pick the larger one.'),
 dict(headline='A better walk,<br>every single day.',points=['From $20.99, down from $27.99.','Several colours to match their mood.','Made for early sunsets.'],note='Fresh air is good for both of you.'))
for x in S[-4:-1]: x.pop('was',None)  # keep the price pill inside its small card
GF='Greatfruit Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('gf0.jpg','center'),('gf2.jpg','center'),('gf3.jpg','center'),('gf1.jpg','center')],
 'Winter Comfort · Lip Care','A little citrus<br>for cold days.',GF,'From $7.00 CAD',None,None,
 dict(headline='Bright scent,<br>soft lips.',body='A natural lip balm with pink grapefruit oil that keeps lips soft through the cold months.',points=['Organic, fair trade shea butter.','Beeswax and hyaluronic acid.','EWG Verified and cruelty free.'],note='Sunshine in a tiny tube.'),
 dict(headline='How to use it,<br>any time.',steps=['Take off the cap.','Raise the balm a few millimetres.','Glide over clean, dry lips.','Reapply after meals or cold walks.'],note='Store it somewhere cool.'),
 dict(headline='Small treat,<br>daily payoff.',points=['From $7 for the 4.5 g tube.','$10 for the 10 g paperboard tube.','Slips into any pocket or purse.'],note='Little habits add up.'))
S+=single(f'{D}-s1.png','xmas-snow','td2.jpg','center','A gift from you to you','Party earrings, all year long.','Radiant Teardrop Statement Earrings','$39.00 CAD')
MT='power-up miracle toner'
S+=car(f'{D}-e3','xmas-snow',[('mt2.jpg','center 68%'),('mt0.jpg','center'),('mt3.jpg','center'),('mt4.jpg','center')],
 'Holiday Glow · Skin Care','Give tired skin<br>a long drink.',MT,'$39.50 CAD',None,None,
 dict(headline='Hydration first,<br>glow second.',body='A hydrating toner that leaves skin smooth, dewy and prepped for the rest of your routine.',points=['Aloe vera calms and hydrates.','Niacinamide helps even out tone.','Tremella mushroom holds moisture.'],note='Made for daily use.'),
 dict(headline='How to use it,<br>step by step.',steps=['Wash your face.','Squeeze a little into your palm.','Tap your hands gently together.','Press onto your face with your palms.'],note='New to it? Do a patch test first.'),
 dict(headline='One easy step<br>worth keeping.',points=['$39.50 for an everyday staple.','Cruelty-free and vegan.','No parabens or sulfates.'],note='Consistency beats perfection.'))
S+=single(f'{D}-s2.png','xmas-gifts','hl2.jpg','center','Two layers, one necklace','Wear your heart, twice.','Heartfelt Layered Chain Necklace','$39.00 CAD')
VS='3 In 1 Vegetable Slicer Manual Kitchen Accessories Grater  shredder For Vegetable Cutter chopper Home Kitchen Supplies Kitchen Gadgets'
S+=car(f'{D}-e4','xmas-ginger',[('vs1.jpg','center'),('vs4.jpg','65% center'),('vs3.jpg','center'),('vs5.jpg','center')],
 'Holiday Sale · Kitchen','Leftovers, meet<br>fresh and crunchy.',VS,'$51.99 CAD','$77.99','Save $26',
 dict(headline='Slice, shred,<br>grind. Done.',body='A hand-cranked slicer with three drum blades that preps vegetables in seconds.',points=['3 sharp stainless steel blades.','BPA-free food grade body.','Suction base keeps it steady.'],note='One tool, less cupboard clutter.'),
 dict(headline='Fresh prep in<br>four steps.',steps=['Press the suction base onto the counter.','Click in the drum blade you want.','Drop in your washed, cut vegetables.','Turn the handle over a bowl.'],note='Keep fingers clear of the blades.'),
 dict(headline='Dinner prep,<br>without the sigh.',points=['$51.99, down from $77.99.','Salads, fries and slaw made easy.','No cord and no batteries.'],note='Eating well starts with easier prep.'))
SP='SADA Home Audio Speakers Computer D-202 Combination Music-Player Subwoofer-Sound-Box Smart-Phones Stereo'
S+=car(f'{D}-e5','xmas-fire',[('sp3.jpg','center'),('sp0.jpg','center'),('sp6.jpg','100% center'),('sp5.jpg','0% center')],
 'Holiday Sale · Home Audio','Turn up the<br>cozy season.',SP,'From $47.99 CAD','$57.99','Save $10',
 dict(headline='Small speakers,<br>fuller sound.',body='A 2.1 speaker set with two speakers and a subwoofer for music, movies and games.',points=['Enhanced bass from the subwoofer.','Works with computers and phones.','Light at just 0.9 kg.'],note='Bluetooth is on the Bluetooth version.'),
 dict(headline='Set up in<br>four steps.',steps=['Put the subwoofer in the middle.','Place one speaker on each side.','Connect your computer or phone.','Set volume and bass on the front knobs.'],note='Press play on your favourite playlist.'),
 dict(headline='Big mood,<br>small price.',points=['From $47.99, down from $57.99.','Movie nights, game days, dance breaks.','Compact enough for a desk or shelf.'],note='The right song can change your day.'))
for x in S[-4:-1]: x.pop('was',None)
S+=single(f'{D}-s3.png','xmas-fire','sd2.jpg','center','For New Year’s Eve','A little shell, a lot of shine.','Shell & Diamond Harmony Set','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
