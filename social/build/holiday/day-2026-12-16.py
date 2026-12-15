from mk import *
D='dec16h'
S=[]
DOG='Dog Clothes Pets Christmas New Year'
S+=car(f'{D}-e1','xmas-fire',[('dog0.jpg','center'),('dog3.jpg','center'),('dog1.jpg','center'),('dog2.jpg','center')],
 'Holiday Sale · Pet Space','Cozy plaid<br>for the pup.',DOG,'From $22.99 CAD','$28.99','Save $6',
 dict(headline='A little cape,<br>big cheer.',body='A red tartan holiday cloak for small dogs, with a fluffy white hood, red bow and pompom.',points=['Soft polyester, lined with white plush.','Button front, easy to slip on.','Sizes S to XL.'],note='Made for the tree photo.'),
 dict(headline='Find the<br>right fit.',steps=["Measure around your dog's chest.",'Pick a size: S fits a 20 cm bust, XL up to 34 cm.','Drape the cape over the back and button the front.','Pull up the hood and snap the photo.']),
 dict(headline='Holiday style,<br>tiny price.',points=['From $22.99, down from $28.99.','Cozy layer for chilly winter walks.','A sweet gift for any small-dog parent.'],note='The cutest guest at every party.'))
SC='Salted Caramel Coffee Bean Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('sc0.jpg','center'),('sc2.jpg','center'),('sc3.jpg','center'),('sc4.jpg','center')],
 'Holiday Sale · Lip Care','Your latte,<br>for your lips.',SC,'From $7.00 CAD',None,None,
 dict(headline='Sweet, salty,<br>a little coffee.',body="Lowen's EWG Verified balm with sea salt and caramel from Vancouver Island Salt Co.",points=['Up-cycled coffee bean essential oil.','Beeswax, organic canola oil and shea butter.','Cruelty free, made with care.'],note='A fan favourite, now permanent.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after coffee, meals and cold air.','Keep it somewhere cool, under 40°C.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='Stocking<br>stuffer gold.',points=['$7.00 to $10.00 a tube.','Natural ingredients you can read.','Perfect for every coffee lover on your list.'],note='Tuck one in every stocking.'))
S+=single(f'{D}-s1.png','xmas-gifts','tm1.png','center 30%','Holiday gift idea','A twist of everyday shine.','Twisted Mill Pendant Necklace','$39.00 CAD')
NK='Neck care Massager Facial Wrinkle  remover Electric Face Massager Best face Massager.'
S+=car(f'{D}-e3','xmas-snow',[('nk0.jpg','center'),('nk1.jpg','center'),('nk4.jpg','center'),('nk2.jpg','center')],
 'Holiday Sale · Beauty Gadget','A spa moment<br>for your neck.',NK,'From $59.99 CAD','$85.99','Save $26',
 dict(headline='Glide, glow,<br>unwind.',body='A rechargeable handheld massager shaped to glide along the neck and jawline.',points=['Modes on the device: LED, EMS, Clean and Hot.','Adjustable level button.','USB charging, about 2 hours to full.'],note='In white or black.'),
 dict(kicker='How to use',headline='Five calm<br>minutes.',steps=['Charge it fully with the USB cable.','Cleanse skin and apply your serum or cream.','Press the power button and choose a mode.','Glide upward from neck to jawline, slowly.'],note='Save this for your night routine.'),
 dict(headline='Self-care<br>you will use.',points=['From $59.99, down from $85.99.','Small enough to keep on your nightstand.','A thoughtful gift for anyone who needs a pause.'],note='Little rituals change everything.'))
S+=single(f'{D}-s2.png','xmas-snow','fb2.jpg','center','Holiday Sale · Digital Health','Your health, on your wrist.','Smart Bracelet Fitness Tracker  Watch Waterproof Heart Rate Blood Pressure Fitness smart Watch','From $23.99 CAD','$27.99','Save $4')
SH='Wild Food Shaker Bundle'
S+=car(f'{D}-e4','xmas-gifts',[('sh0.jpg','center'),('sh2.jpg','center'),('sh5.jpg','center'),('sh6.jpg','center')],
 'Holiday Sale · Sips & Pantry','A wild pantry,<br>gift-wrapped.',SH,'From $43.00 CAD',None,None,
 dict(headline='Where forest<br>meets foothill.',body='Wild food seasoning shakers in bundles of 2, 3 or 4.',points=['Forest Forage: evergreen notes of nettle and usnea.','Mountain Spice: smoked chaga and rosehip.','Add Wild Ras El-Hanout and Wild Bloom in bigger sets.'],note='Season by compass, not recipe.'),
 dict(headline='Shake it<br>on anything.',steps=['Pick your bundle: 2, 3 or 4 shakers.','Shake over roasted veggies, eggs or meats.','Mix into soups, stews and marinades.','Finish holiday dishes with a final sprinkle.']),
 dict(headline='The host gift<br>they will use.',points=['Wild Essentials 2-piece: $43.00.','The Trifecta 3-piece: $87.00.','The Alchemist’s Pantry 4-piece: $118.00.'],note='Better than another bottle of wine.'))
BL='450ML Mini Portable Blender Mixer Cooking Appliances Food Processor Food Mixers Smoothie Blenders Cup Juicers Kitchen Appliance'
S+=car(f'{D}-e5','xmas-fire',[('bl0.jpg','center'),('bl3.jpg','center'),('bl6.jpg','center'),('bl4.jpg','center')],
 'Holiday Sale · Kitchen','Smoothies<br>anywhere.',BL,'From $54.99 CAD','$78.99','Save $24',
 dict(headline='Blend on<br>the go.',body='A 450 ml rechargeable blender cup with a six-blade 304 stainless steel cutter.',points=['Up to 18000 rpm for smoothies and crushed ice.','1500 mAh battery, charges by USB.','Telescopic body folds down to travel size.'],note='In pink or blue.'),
 dict(headline='Fresh in<br>a minute.',steps=['Extend the cup and add fruit, veg and liquid.','Close the lid tightly.','Press the switch and let it blend.','Pour, rinse and fold it away.'],note='Smoothies, shakes, dressings and more.'),
 dict(headline='A gift for<br>busy mornings.',points=['From $54.99, down from $78.99.','Fits a backpack, gym bag or desk drawer.','Easy-clean silicone and ABS body.'],note='New year, new smoothie habit.'))
S+=single(f'{D}-s3.png','xmas-ginger','ar0.jpg','center','Holiday gift idea','Bold gold, made for parties.','Arcadia Goldtone Studs','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
