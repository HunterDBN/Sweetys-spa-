from mk import *
D='dec20h'
S=[]
CH='Washable Cat Nest - Warm Cat House'
S+=car(f'{D}-e1','xmas-fire',[('wc3.jpg','center'),('wc1.jpg','center'),('wc5.jpg','center'),('wc2.jpg','center')],
 'Holiday Sale · Pet Space','A tiny cottage<br>for your cat.',CH,'$61.99 CAD','$88.99','Save $27',
 dict(headline='Warm, snug<br>and safe.',body='A plush indoor cat house that holds in warmth and gives your cat a quiet place to hide.',points=['Soft plush and PP cotton keep the heat in.','Thick, reversible cushion for summer and winter.','Stable 2-in-1 shape, kind to older joints.'],note='Size S: 38 x 33 x 41 cm.'),
 dict(headline='Set up in<br>a minute.',steps=['Pick a quiet, warm corner of the room.','Place the reversible cushion inside.','Let your cat explore it at their own pace.','Wash the fabric whenever it needs a refresh.'],note='Lightweight, so it moves room to room.'),
 dict(headline='The gift that<br>gets napped in.',points=['$61.99, down from $88.99.','Washable, so it stays fresh all year.','Green or Tibetan blue curtain styles.'],note='Every cat deserves a cozy hideaway.'))
HL='Be Local Honey Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('hl0.jpg','center'),('hl2.jpg','center'),('hl1.jpg','center'),('hl5.jpg','center')],
 'Holiday Sale · Lip Care','Honey-sweet lips<br>all winter.',HL,'From $7.00 CAD',None,None,
 dict(headline='Real honey,<br>real care.',body="A Lowen's EWG Verified lip balm made in Calgary with honey from ABC Bees hives.",points=['Unrefined honey and fair-trade shea butter.','Vegetable hyaluronic acid to hydrate.','Calgary harvested beeswax. Cruelty free.'],note='A Be Local Calgary collaboration.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and in cold air.','Keep it under 40°C so it stays firm.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='Small gift,<br>big local love.',points=['$7.00 to $10.00 a tube.','Supports local Canadian producers.','The stocking stuffer everyone reaches for.'],note='Grab one for you too.'))
S+=single(f'{D}-s1.png','xmas-gifts','rh2.jpg','center','Holiday gift idea','A heart that catches the light.','Radiant Heart Diamond Necklace','$39.00 CAD')
EP='Electric Salt And Pepper Grinder'
S+=car(f'{D}-e3','xmas-snow',[('ep2.jpg','center'),('ep1.jpg','center'),('ep3.jpg','center'),('ep7.jpg','center')],
 'Holiday Sale · Kitchen','Season with<br>one hand.',EP,'From $21.99 CAD',None,None,
 dict(headline='Press a button,<br>get flavour.',body='A battery-powered salt and pepper grinder you work with one hand at the touch of a button.',points=['Stainless steel with a ceramic grinding core.','BPA-free acrylic window shows what is left.','Bottom cover stops leaks and keeps spices fresh.']),
 dict(kicker='How to use',headline='Fill, set,<br>press.',steps=['Open it and add the batteries.','Fill the chamber with salt or peppercorns.','Adjust the grind from fine to coarse.','Hold over your dish and press the button.'],note='Save this for your holiday hosting.'),
 dict(headline='A hosting gift<br>under $25.',points=['From $21.99 a grinder.','Silver, white, black or red, plus sets.','Looks smart on any holiday table.'],note='Less effort, more flavour.'))
S+=single(f'{D}-s2.png','xmas-fire','hs0.jpg','center','Holiday Sale · Balms','Three salves, one heritage gift.','The Heritage Salve Collection','$65.00 CAD','$68.00','Save $3')
RW='Round screen smart watch'
S+=car(f'{D}-e4','xmas-gifts',[('rw0.jpg','center'),('rw1.jpg','center'),('rw6.jpg','center'),('rw2.jpg','center')],
 'Holiday Sale · Digital Health','Classic look,<br>smart inside.',RW,'$77.99 CAD','$87.99','Save $10',
 dict(headline='Your day,<br>on your wrist.',body='A round smart watch with a 1.2 inch colour screen that links to your phone by Bluetooth.',points=['Tracks steps, distance, calories and sleep.','Heart rate and blood pressure readings.','Call, message and drink-water reminders.'],note='Works with the H Band app.'),
 dict(headline='Pair it,<br>wear it.',steps=['Charge it on the magnetic charger.','Install the H Band app on your phone.','Pair the watch by Bluetooth.','Turn your wrist to wake the screen.'],note='iOS 8.0+ and Android 4.4+.'),
 dict(headline='Smart gift,<br>timeless style.',points=['$77.99, down from $87.99.','Up to 7 days of normal use per charge.','Mesh steel or leather strap styles.'],note='Start the new year on track.'))
KN='7 Inch Hand Forged Stainless Steel Kitchen Knife'
S+=car(f'{D}-e5','xmas-snow',[('kn0.jpg','center'),('kn1.jpg','center'),('kn2.jpg','center'),('kn4.jpg','center')],
 'Holiday Sale · Kitchen','The knife every<br>cook wants.',KN,'From $55.99 CAD','$83.99','Save $28',
 dict(headline='Hand forged,<br>razor ready.',body='A 7 inch hand-forged stainless steel knife with a sharp, durable blade for slicing and dicing.',points=['Comfortable, well-balanced handle.','Hammered finish on the blade.','Multipurpose: meat, veggies and more.'],note='Optional PU leather sleeve.'),
 dict(headline='Slice like<br>a pro.',steps=['Pick your style, with or without the sleeve.','Use it on a wooden or plastic board.','Hand wash and dry it right after use.','Store it in the sleeve to protect the edge.'],note='Sharp blade, handle with care.'),
 dict(headline='Under his tree<br>this year.',points=['From $55.99, down from $83.99.','Modern minimalist look in any kitchen.','A gift he will use every single day.'],note='Holiday cooking, upgraded.'))
S+=single(f'{D}-s3.png','xmas-gifts','ps2.jpg','center','Holiday gift idea','Seven pearls of pure grace.','Pearl Serenity Necklace','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
