from mk import *
D='dec27h'
S=[]
GB='Double-Sided Pet Dematting & Grooming Brush – Stainless Steel Hair Removal Comb for Dogs & Cats | Deshedding Tool'
S+=car(f'{D}-e1','xmas-snow',[('gb3.jpg','center'),('gb2.jpg','center'),('gb4.jpg','center'),('gb12.jpg','center')],
 'Winter Coat Care · Pet Space','Less fur on<br>the sofa.',GB,'From $41.99 CAD',None,None,
 dict(headline='Two sides,<br>one easy brush.',body='One side works through mats and tangles. The other lifts out loose, shedding hair.',points=['Durable stainless steel teeth.','Button releases collected fur.','Non-slip grip, even when wet.'],note='For dogs and cats of all sizes.'),
 dict(headline='Smooth coat,<br>four calm steps.',steps=['Start on a dry, relaxed pet.','Use the finer side on tangles.','Flip it to lift out loose hair.','Press the button to clear the fur.'],note='Go gently and take breaks.'),
 dict(headline='Good for them,<br>easy for you.',points=['From $41.99, in two sizes.','Two tools in one handle.','Helps spread natural coat oils.'],note='Ten quiet minutes together counts.'))
FC='Funky Cold Camelina Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('fc0.jpg','center'),('fc2.jpg','center'),('fc3.jpg','center'),('fc1.jpg','center')],
 'Winter Comfort · Lip Care','Cold outside,<br>soft lips inside.',FC,'From $7.00 CAD',None,None,
 dict(headline='Prairie grown,<br>lip approved.',body='An unflavoured balm made with camelina oil grown and pressed in southern Saskatchewan.',points=['Organic, fair trade shea butter.','Beeswax and hyaluronic acid.','EWG Verified and cruelty free.'],note='No flavour, no fuss.'),
 dict(headline='How to use it,<br>any time.',steps=['Take off the cap.','Raise the balm a few millimetres.','Glide over clean, dry lips.','Reapply before you head outside.'],note='Store it somewhere cool.'),
 dict(headline='A simple balm<br>worth keeping.',points=['From $7 for the 4.5 g tube.','$10 for the 10 g paperboard tube.','Great if you skip flavoured balms.'],note='Small care, every day.'))
S+=single(f'{D}-s1.png','xmas-snow','fp1.jpg','center','A little winter bloom','Flowers that last all season.','Floral Pearl Pendant Necklace','$39.00 CAD')
HG='holy grail daily serum'
S+=car(f'{D}-e3','xmas-snow',[('hg2.jpg','center 62%'),('hg0.jpg','center'),('hg3.jpg','center'),('hg4.jpg','center')],
 'Holiday Glow · Skin Care','A smoothie<br>for your skin.',HG,'$39.50 CAD',None,None,
 dict(headline='Fresh, juicy,<br>hydrated.',body='A daily serum that brings moisture and glow back to skin that feels dull and dry.',points=['Niacinamide in the daily mix.','Watermelon and kiwi fruit extracts.','Centella and panthenol for comfort.'],note='Made for all skin types.'),
 dict(headline='How to use it,<br>step by step.',steps=['Wash your face, then apply toner.','Squeeze a dime-sized amount.','Gently rub your hands together.','Pat the serum onto your face.'],note='New to it? Do a patch test first.'),
 dict(headline='One serum,<br>every morning.',points=['$39.50 for a daily staple.','Leaping Bunny certified and vegan.','No parabens or sulfates.'],note='Show up for yourself daily.'))
S+=single(f'{D}-s2.png','xmas-gifts','ro1.jpg','center','A gift from you to you','Small drops, big glow.','Radiant Oval Drop Earrings','$39.00 CAD')
CB='Multifunction Chopping Blocks Sinks Drain Basket Cutting Board Vegetable & Meat Kitchen Accessories'
S+=car(f'{D}-e4','xmas-ginger',[('cb0.jpg','center'),('cb2.jpg','center'),('cb1.jpg','center'),('cb6.jpg','center')],
 'Holiday Sale · Kitchen','More counter,<br>less mess.',CB,'From $30.99 CAD','$47.99','Save $17',
 dict(headline='Chop, rinse,<br>drain. One board.',body='A cutting board and drain basket in one that can sit right over your sink.',points=['Sliding board over a deep tray.','Built-in basket drains rinsed veg.','About 36 x 23 x 4 cm.'],note='In green or blue.'),
 dict(headline='Dinner prep in<br>four steps.',steps=['Set the board over the sink.','Rinse your veg in the basket.','Slide the board across and chop.','Tip into the pan, then rinse clean.'],note='Check that it sits steady first.'),
 dict(headline='Small kitchens<br>will love it.',points=['From $30.99, down from $47.99.','Keeps the wet work in the sink.','Handles make it easy to carry.'],note='Clear counter, clearer head.'))
for x in S[-4:-1]: x.pop('was',None)  # keep the price pill inside its small card
HD='Hexagonal Rubber Dumbbell Set for Men & Women'
S+=car(f'{D}-e5','xmas-gifts',[('hd3c.jpg','center'),('hd1c.jpg','center'),('hd0c.jpg','center'),('hd4c.jpg','center')],
 'Holiday Sale · Home Fitness','Start the year<br>feeling strong.',HD,'From $88.99 CAD','$109.99','Save $21',
 dict(headline='Light weights,<br>steady progress.',body='Compact hex dumbbells for toning and building strength at home.',points=['Flat sides stop them rolling away.','PVC coating is kind to floors.','Textured handle for a firm grip.'],note='Five sets, in black or pink.'),
 dict(headline='A simple first<br>routine.',steps=['Warm up for five minutes.','Do 10 slow curls on each arm.','Do 10 overhead presses.','Rest, then repeat twice more.'],note='Pick a weight you can control.'),
 dict(headline='A gym that fits<br>under the bed.',points=['From $88.99, down from $109.99.','Works arms, chest, core and back.','Stores in the smallest corner.'],note='You only have to begin.'))
for x in S[-4:-1]: x.pop('was',None)
S+=single(f'{D}-s3.png','xmas-fire','tc2.jpg','center','Wear your own story','A little gold to remember.','Timeless Coin Pendant Necklace','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
