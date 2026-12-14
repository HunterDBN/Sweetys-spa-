from mk import *
D='dec15h'
S=[]
ELF='Fashion Christmas Clothes Green Elf Pet Dog Christmas Costume'
S+=car(f'{D}-e1','xmas-fire',[('elf0.jpg','center'),('elf1.jpg','center'),('elf4.jpg','center'),('elf2.jpg','center')],
 'Holiday Sale · Pet Space','Santa’s newest<br>little helper.',ELF,'From $19.99 CAD','$30.99','Save $11',
 dict(headline='Holiday cheer,<br>dog sized.',body='A festive cotton costume for dogs in two looks: a green elf suit or a red Santa ride.',points=['Saddle-shaped design that is easy to put on.','Adjustable bust from S to 2XL.','Keeps your pet warm and cozy outdoors.'],note='Get Santa running around the house.'),
 dict(headline='Pick the<br>right size.',steps=["Measure your dog's chest and back length.",'Choose a size: S fits a 36 to 48 cm chest, 2XL up to 94 cm.','Slip it over the back and fasten under the chest.','Snap the photo before they run off.']),
 dict(headline='Big laughs,<br>small price.',points=['Green elf from $19.99, down from $30.99.','Red Santa ride from $25.99, down from $39.99.','A fun gift for every dog parent you know.'],note='The star of every holiday card.'))
LIP='Brown Sugar Baby Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('lip0.jpg','center'),('lip2.jpg','center'),('lip3.jpg','center'),('lip4.jpg','center')],
 'Holiday Sale · Lip Care','Sweet as<br>holiday baking.',LIP,'From $7.00 CAD',None,None,
 dict(headline='A happy<br>accident.',body="Lowen's ran out of cinnamon while testing a mini doughnut flavour, added more brown sugar, and a favourite was born.",points=['Made with real, fair trade brown sugar.','Beeswax, organic canola oil and shea butter.','EWG Verified and cruelty free.'],note='Smells like the cookie tray.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and time outdoors.','Store it somewhere cool, under 40°C.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='Stocking<br>stuffer gold.',points=['$7.00 to $10.00 a tube.','Simple ingredients you can trust.','A sweet little gift for everyone on your list.'],note='Pair it with Peppermint Pouty for a festive duo.'))
S+=single(f'{D}-s1.png','xmas-gifts','hc0.jpg','center','Holiday Sale · Sips','Dark, smooth, sugar-free cocoa.','Organic Sugar Free Elderberry Hot Chocolate: Midnight Edition','From $24.00 CAD')
HA='Pure Hyaluronic Acid Serum'
S+=car(f'{D}-e3','xmas-snow',[('ha3.png','center'),('ha2.png','center'),('ha1.jpg','center 30%'),('ha3.png','center')],
 'Holiday Sale · Skin Care','Winter skin,<br>hydrated.',HA,'From $57.95 CAD',None,None,
 dict(headline='A moisture<br>magnet.',body='Viva Pure Hyaluronic Acid Serum helps your skin hold on to its natural moisture from morning to night.',points=['Hyaluronic acid draws hydration into the skin.','Supports a plump, fresh-looking complexion.','Helps skin stay hydrated all day long.'],note='Your answer to dry, heated-indoor air.'),
 dict(kicker='How to use',headline='Press in,<br>seal it in.',steps=['Cleanse and leave your skin slightly damp.','Press a few drops into face and neck.','Follow with your moisturizer to seal it in.','Repeat morning and evening.'],note='Save this for your winter routine.'),
 dict(headline='Glow that<br>lasts all day.',points=['15 ml from $57.95, or 30 ml for $110.95.','Hydration that keeps working from morning to night.','A thoughtful self-care gift.'],note='Hydrated skin is happy skin.'))
S+=single(f'{D}-s2.png','xmas-snow','bean8.jpg','center','Holiday Sale · Winter warmth','Cozy from ears to neck.','1Set Winter Beanie Hat Scarf Set Women Warm Knitting Skull Cap Neck Warmer For Walking Running Hiking Camping Outdoors Gift','$24.99 CAD','$49.99','Save $25')
GLOBE='1Pc 13.78FT Christmas Snow Globe String Light Battery Powered 10 LED Bulbs Indoor Christmas Lights With Pine Needles Snowflakes Berries'
S+=car(f'{D}-e4','xmas-gifts',[('globe8.jpg','center'),('globe2.jpg','center'),('globe7.jpg','center'),('globe8.jpg','center 30%')],
 'Holiday Sale · Decor','Tiny snow globes<br>that glow.',GLOBE,'$32.99 CAD',None,None,
 dict(headline='Christmas in<br>every bulb.',body='Ten globe bulbs filled with pine needles, snowflakes and berries on a 13.78 ft string.',points=['2 warm white LEDs in each globe.','Steady or flashing light modes.','Shatter-resistant PET, not glass.'],note='Made for indoor decorating.'),
 dict(headline='Light it<br>up.',steps=['Insert 3 AA batteries (not included).','Drape it on the tree, mantel or window.','Pick steady or flashing mode.','Dim the room lights and enjoy.'],note='Indoor use only, not waterproof.'),
 dict(headline='Instant<br>holiday magic.',points=['Just $32.99 CAD.','No outlet needed, so it goes anywhere.','A cozy gift for anyone who loves Christmas.'],note='The glow everyone will ask about.'))
GR='Portable Electric Coffee Bean Grinder Mill Kitchen Tool Herbs Salt Pepper Spices Nuts Grains Mini Medicine Flour Powder Crusher'
S+=car(f'{D}-e5','xmas-fire',[('grind10.jpg','center'),('grind9.jpg','center'),('grind8.jpg','center'),('grind9.jpg','center')],
 'Holiday Sale · Kitchen','Fresh grounds,<br>every morning.',GR,'$47.99 CAD','$78.99','Save $31',
 dict(headline='Small grinder,<br>big flavour.',body='A compact electric grinder with stainless steel blades for fast, even grinding.',points=['Grinds coffee beans, nuts, seeds, herbs and spices.','Clear lid so you can watch the grind.','50 g capacity, cleaning brush included.'],note='In white, purple or black.'),
 dict(headline='Grind in<br>seconds.',steps=['Fill the bowl with beans or spices.','Close the clear lid.','Press and hold the button for 10 to 30 seconds.','Release, pour, and brush it clean.'],note='Hold longer for a finer grind.'),
 dict(headline='A gift for<br>coffee lovers.',points=['$47.99, down from $78.99.','Fresh-ground coffee beats pre-ground every time.','Doubles as a spice grinder for holiday baking.'],note='Wrap it with a bag of their favourite beans.'))
S+=single(f'{D}-s3.png','xmas-ginger','stud0.jpg','center','Holiday gift idea','A bow on every gift.','Bow & Heart Charm Studs','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
