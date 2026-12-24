from mk import *
D='dec25h'
S=[]
CG='Meixi Coffee, Labor-saving Grinder, Coffee Ceramic Core Grinder, Hand-cranked Grinder, Steel Core Portable Manual Grinder'
S+=car(f'{D}-e1','xmas-fire',[('cg3.jpg','center'),('cg4.jpg','center'),('cg5.jpg','center'),('cg0.jpg','center')],
 'Holiday Sale · Kitchen','Christmas morning,<br>freshly ground.',CG,'$92.99 CAD','$102.99','Save $10',
 dict(headline='Small grinder,<br>slow morning.',body='A slim, hand-cranked coffee grinder that turns whole beans into a fresh cup, no outlet needed.',points=['Stainless steel build.','Holds 30 g of beans at a time.','35 g powder bin catches the grounds.'],note='Five styles to choose from.'),
 dict(headline='Fresh coffee in<br>four steps.',steps=['Fill the top with up to 30 g of beans.','Close it and hold the body steady.','Turn the handle until it spins freely.','Open the powder bin and brew.'],note='Grind right before you brew.'),
 dict(headline='A ritual worth<br>waking up for.',points=['$92.99, down from $102.99.','Portable, so it travels with you.','Handsome enough to leave out.'],note='Let the first cup be a slow one.'))
BS='Neck-protecting sloped pet feed bowl Stand'
S+=car(f'{D}-e2','xmas-gifts',[('bs0.jpg','center'),('bs2.jpg','center'),('bs5.jpg','center'),('bs3.jpg','center')],
 'Holiday Sale · Pet Space','They get Christmas<br>dinner too.',BS,'From $20.99 CAD','$43.99','Save $23',
 dict(headline='Raised, tilted,<br>easy to reach.',body='A clear bowl on a raised, sloped stand that brings meals closer to your cat or small dog.',points=['Sloped so food is easier to reach.','11 cm tall with a gold tone frame.','Choose a single or a double bowl.'],note='Pretty beside any kitchen wall.'),
 dict(headline='Set the table<br>for your pet.',steps=['Place the stand on a flat floor.','Set the clear bowl in the frame.','Add kibble, wet food or fresh water.','Lift the bowl out to wash it.'],note='Double bowl: food on one side, water on the other.'),
 dict(headline='A small upgrade<br>they feel daily.',points=['From $20.99, down from $43.99.','Looks like decor, works every day.','Single or double to suit your home.'],note='Good manners start at mealtime.'))
for x in S[-4:-1]: x.pop('was',None)  # keep the price pill inside its small card
S+=single(f'{D}-s1.png','xmas-snow','pd2.jpg','center','Christmas Day sparkle','Pearls for the family photo.','Pearl And Diamond Harmony Earrings','$39.00 CAD')
MD='moon dust powder cleanser'
S+=car(f'{D}-e3','xmas-snow',[('md2.jpg','center 75%'),('md1.jpg','center'),('md0.jpg','center'),('md3.jpg','center')],
 'Holiday Glow · Skin Care','Wash the day off,<br>keep the glow.',MD,'$39.50 CAD',None,None,
 dict(headline='Powder first,<br>lather second.',body='A powder face cleanser that turns into a soft lather in damp hands and leaves skin feeling fresh.',points=['Rice powder for gentle exfoliation.','Hyaluronic acid for hydration.','Sea buckthorn oil and centella.'],note='A dime-sized tap is all it takes.'),
 dict(headline='How to use it,<br>step by step.',steps=['Wet your face.','Tap a dime-sized amount in a damp palm.','Rub hands together, no added water.','Wash, leave on 1 to 3 minutes, rinse.'],note='New to it? Do a patch test first.'),
 dict(headline='A little pouch<br>of calm.',points=['$39.50 for a full face ritual.','Cruelty-free and vegan.','A powder, so it packs neatly.'],note='Five quiet minutes count.'))
S+=single(f'{D}-s2.png','xmas-gifts','bb2.jpg','center','Treat yourself today','Wings for the year ahead.','Butterfly Blossom Pendant Necklace','$39.00 CAD')
LB="Lime in 'da Coconut Lip Balm"
S+=car(f'{D}-e4','xmas-ginger',[('lb0.jpg','center'),('lb3.jpg','center'),('lb4.jpg','center'),('lb0.jpg','30% center')],
 'Stocking Treat · Lip Care','A tropical escape<br>for winter lips.',LB,'From $7.00 CAD',None,None,
 dict(headline='Sunny flavour,<br>soft lips.',body='A coconut oil lip balm with a splash of lime essential oil, made for lips that need some care.',points=['Organic, fair trade coconut oil.','Beeswax and shea butter.','EWG Verified and cruelty free.'],note='Smells like somewhere warmer.'),
 dict(headline='How to use it,<br>any time.',steps=['Take off the cap.','Push the paper tube up from the base.','Glide over clean, dry lips.','Reapply after meals or cold walks.'],note='Keep it somewhere cool so it stays firm.'),
 dict(headline='Small price,<br>big mood lift.',points=['From $7 for the 4.5 g tube.','$10 for the 10 g paperboard tube.','Fits a pocket, purse or gift bag.'],note='Be kind to yourself in small ways.'))
PR='Mini Smart Projector – Portable 4K WiFi6 Design for Home Theater & Outdoor Movies'
S+=car(f'{D}-e5','xmas-fire',[('pr5.jpg','center'),('pr6.jpg','center'),('pr5.jpg','center'),('pr6.jpg','center')],
 'Holiday Sale · Movie Night','Christmas movies,<br>wall to wall.',PR,'$128.99 CAD','$154.99','Save $26',
 dict(headline='Big screen,<br>tiny projector.',body='A portable smart projector that streams movies, shows and games onto almost any wall.',points=['Supports 4K video decoding.','WiFi6 and Bluetooth connectivity.','Picture size from 40 to 130 inches.'],note='Small enough to carry room to room.'),
 dict(headline='Movie night in<br>four steps.',steps=['Set it on a table facing a clear wall.','Plug it in and connect to your WiFi.','Tilt it to aim; keystone adjusts itself.','Dim the lights and pass the popcorn.'],note='A darker room gives a better picture.'),
 dict(headline='One gift for<br>the whole couch.',points=['$128.99, down from $154.99.','Living room now, backyard in summer.','No big TV taking over the wall.'],note='The best seat is next to your people.'))
S+=single(f'{D}-s3.png','xmas-fire','gb0.jpg','center','Tonight’s finishing touch','Gold that glows like firelight.','Gilded Grace Stretch Bangle','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
