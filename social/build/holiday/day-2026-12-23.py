from mk import *
D='dec23h'
S=[]
CT='Cat Mattress – Plush Soft Bed for Small Pets and Cats'
S+=car(f'{D}-e1','xmas-fire',[('ct0.jpg','center bottom'),('ct2.jpg','center'),('ct7.jpg','center'),('ct8.jpg','center')],
 'Holiday Sale · Pet Space','The fluffiest spot<br>by the fire.',CT,'From $49.99 CAD','$84.99','Save $35',
 dict(headline='A soft, warm<br>place to land.',body='A super soft plush bed filled with PP cotton, so cats and small dogs can sink in and sleep deeply.',points=['Thick 4 cm plush, warm on cold days.','Anti-slip dotted base stays put.','Lightweight and easy to move.'],note='Lots of colours, 40 cm to 120 cm.'),
 dict(headline='Cozy in<br>four steps.',steps=['Measure your pet curled up, then pick a size.','Set the bed in a warm, quiet corner.','Machine wash or hand wash as needed.','Dry it in the sun to keep it fluffy.'],note='A favourite blanket helps them settle.'),
 dict(headline='A gift they will<br>actually use.',points=['From $49.99, down from $84.99.','Washable, so it stays fresh.','Pure colours that suit any room.'],note='Kittens approve.'))
OB='One-button Press Type Ice Mold Box Plastics Ice Cube Maker Ice Tray Mold With Storage Box With Lid Bar Kitchen Accessories'
S+=car(f'{D}-e2','xmas-gifts',[('ob4.jpg','center'),('ob6.jpg','center'),('ob3.jpg','center'),('ob8.jpg','center')],
 'Holiday Sale · Hosting','Ice for the whole<br>party, one press.',OB,'From $28.99 CAD','$44.99','Save $16',
 dict(headline='Press once,<br>pour happy.',body='An ice tray and storage box in one. Press the button and the cubes drop, ready for the next round.',points=['Releases 32 or 64 cubes easily.','Food-grade, BPA-free material.','Lid and ice scoop included.'],note='Green, yellow, white or purple.'),
 dict(headline='Party ice,<br>made easy.',steps=['Fill the tray with water and close the lid.','Freeze until the cubes are solid.','Press the button to release them.','Store in the box and serve with the scoop.'],note='Add berries or mint for festive cubes.'),
 dict(headline='The host’s<br>secret helper.',points=['From $28.99, down from $44.99.','No twisting or banging trays.','Stacks neatly in the freezer.'],note='Cheers to an easier holiday.'))
S+=single(f'{D}-s1.png','xmas-gifts','ps0.jpg','center','Holiday gift idea','Christmas green, all year long.','Radiant Pearl and Diamond Set','$49.00 CAD')
HM='Steam-free Multifunctional Conditioner Deep Repair Hair Mask'
S+=car(f'{D}-e3','xmas-snow',[('st0.jpg','center bottom'),('st2.jpg','center'),('st5.jpg','center'),('st2.jpg','center')],
 'Holiday Sale · Hair Care','Soft hair for<br>party season.',HM,'From $22.99 CAD',None,None,
 dict(headline='A drink for<br>dry winter hair.',body='A rich 120 ml hair mask that moisturizes and nourishes, with no steaming needed.',points=['Hydrates and helps calm frizz.','Helps strengthen hair against breakage.','Cares for colour after dyeing.'],note='Rich, creamy and easy to use.'),
 dict(headline='Your at-home<br>hair ritual.',steps=['Shampoo and squeeze out extra water.','Smooth the mask through mid-lengths and ends.','Leave it on for a few minutes.','Rinse well and style as usual.'],note='Save this for your next wash day.'),
 dict(headline='Salon feeling,<br>your own shower.',points=['From $22.99 for a 120 ml jar.','No steamer, no appointment.','A small luxury to gift or keep.'],note='You deserve ten quiet minutes.'))
S+=single(f'{D}-s2.png','xmas-snow','ab2.jpg','center','Holiday gift idea','A little butterfly, a big new chapter.','Abalone Butterfly Charm Necklace','$39.00 CAD')
TR='Smart Tally Counter Ring with Bluetooth & App Control'
S+=car(f'{D}-e4','xmas-ginger',[('tr5.jpg','center'),('tr6.jpg','center'),('tr7.jpg','center'),('tr4.jpg','center')],
 'Holiday Sale · Digital Health','Count what<br>matters to you.',TR,'$52.99 CAD','$63.99','Save $11',
 dict(headline='One tap,<br>one count.',body='A wearable counter that syncs to your phone by Bluetooth, for breaths, reps, prayers or rounds.',points=['Saves your count history in the app.','Built-in reminders for each session.','Rechargeable, with magnetic USB charging.'],note='Available in black or white.'),
 dict(headline='Start a<br>daily practice.',steps=['Charge it with the magnetic USB cable.','Pair the ring with the app by Bluetooth.','Tap once for each breath, rep or prayer.','Set a reminder and check your history.'],note='Start with ten slow breaths.'),
 dict(headline='A gift for their<br>new year goals.',points=['$52.99, down from $63.99.','Discreet enough for work or the gym.','Keeps both hands free.'],note='Small counts become big habits.'))
RS='Rain Shower Head Set Filter Pressurized Bath Shower Head Set'
S+=car(f'{D}-e5','xmas-fire',[('rs0.jpg','center'),('rs2.jpg','center'),('rs5.jpg','center'),('rs6.jpg','center')],
 'Holiday Sale · Bath Rituals','Turn your shower<br>into a spa.',RS,'$38.99 CAD','$60.99','Save $22',
 dict(headline='Filtered rain,<br>every morning.',body='A handheld rain shower head with a filter inside the handle and a wide 110 mm face.',points=['Pressurized spray for a fuller shower.','Filtered and regular water modes.','Slow-stop mode while you lather.'],note='White, pink or black.'),
 dict(headline='Swap it in<br>minutes.',steps=['Unscrew your old handheld shower head.','Check the filter is seated in the handle.','Screw the new one onto your G1/2 hose.','Run the water and pick your mode.'],note='Change the filter when it looks used.'),
 dict(headline='Everyday escape,<br>small price.',points=['$38.99, down from $60.99.','ABS and 304 stainless steel build.','No renovation needed.'],note='Shown price: PP cotton filter version.'))
S+=single(f'{D}-s3.png','xmas-ginger','hp0.jpg','center','Holiday gift idea','One heart, one pearl, all love.','Heart & Pearl Harmony Pendant','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
