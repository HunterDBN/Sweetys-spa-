from mk import *
D='dec21h'
S=[]
PB='Removable Pet bed Mat Sofa Dog Bed Plush Pet Bed'
S+=car(f'{D}-e1','xmas-fire',[('rb0.jpg','center'),('rb1.jpg','center'),('rb11.jpg','center'),('rb7.jpg','center')],
 'Holiday Sale · Pet Space','A plush sofa<br>just for them.',PB,'From $71.99 CAD','$102.99','Save $31',
 dict(headline='Soft, warm<br>and theirs.',body='A plush pet bed mat with raised bolster sides that your dog or cat can sink into.',points=['Super soft velvet outer layer, kind to skin.','Polyester inner layer keeps pets warm.','Button up the soft sides to lift them.'],note='Pink, grey and coffee tones.'),
 dict(headline='Settle in<br>for winter.',steps=['Pick the size and shape that fits your pet.','Lay it on the floor, sofa or bed.','Do up the buttons to lift the sides.','Choose a washable style for easy care.'],note='Washable styles come apart for cleaning.'),
 dict(headline='The gift they<br>sleep on daily.',points=['From $71.99, down from $102.99.','Doubles as a cozy sofa cover.','Round or right angle, XS to 2XL.'],note='Every pet deserves a warm spot.'))
MM='Cool Mint Mojito Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('mm3.jpg','center'),('mm2.jpg','center'),('mm0.jpg','center'),('mm4.jpg','center')],
 'Holiday Sale · Lip Care','A cool minty<br>kiss for winter.',MM,'From $7.00 CAD',None,None,
 dict(headline='Mint, lime<br>and real care.',body="A Lowen's EWG Verified lip balm with mint, lime and a touch of rum that nourishes and hydrates.",points=['Organic fair-trade shea butter and beeswax.','Vegetable hyaluronic acid to hydrate.','Cruelty free, naturally flavoured.'],note='Made by Lowen\'s Natural Skincare.'),
 dict(headline='Swipe on,<br>feel the cool.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and in cold air.','Keep it under 40°C so it stays firm.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='The fresh pick<br>for stockings.',points=['$7.00 to $9.00 a tube.','Soft, smooth lips all day long.','A tiny gift that feels like a getaway.'],note='Grab one for you too.'))
S+=single(f'{D}-s1.png','xmas-gifts','cs2.jpg','center','Holiday gift idea','Sun and moon, made to shine.','Celestial Harmony Studs','$39.00 CAD')
DM='deep submerge infusing reusable mask'
S+=car(f'{D}-e3','xmas-snow',[('dm0.jpg','top'),('dm4.jpg','center'),('dm2.jpg','top'),('dm1.jpg','center')],
 'Holiday Sale · Skin Care','A mini spa night<br>on repeat.',DM,'$25.00 CAD',None,None,
 dict(headline='Seal in<br>the glow.',body='A reusable silicone face mask that locks your serum or moisturizer in so your skin drinks it up.',points=['Stops products from evaporating.','Max hydration and better absorption.','Sustainable and reusable, again and again.'],note='By Skincare for Weirdos.'),
 dict(kicker='How to use',headline='Four steps<br>to glowing.',steps=['Wash your face and apply toner.','Apply a good amount of serum or moisturizer.','Put on the mask for up to 1 hour.','Rinse it, dry it, pack it in its pouch.'],note='Save this for your next self-care night.'),
 dict(headline='Glow that<br>keeps giving.',points=['$25.00, reusable for many masks.','Gets more from the skincare you own.','A sweet gift for the skincare lover.'],note='Holiday glow, sorted.'))
S+=single(f'{D}-s2.png','xmas-fire','fe3.jpg','center','Holiday Sale · Skin Care','Bright eyes for every holiday party.','Firming Eye Cream','$51.95 CAD')
OS='2 In 1 Oil Sprayer Bottle BBQ Cooking Oil Dispenser Olive Oil Pourers Sprayer Kitchen Baking Oil Mister Vinegar Bottle'
S+=car(f'{D}-e4','xmas-gifts',[('os5.jpg','center'),('os3.jpg','center'),('os4.jpg','center'),('os6.jpg','center')],
 'Holiday Sale · Kitchen','Spray it or<br>pour it.',OS,'From $25.99 CAD','$39.99','Save $14',
 dict(headline='Two tools,<br>one bottle.',body='A glass oil bottle that switches between a fine spray and a controlled pour.',points=['Opens when tilted, closes when upright.','Wide-angle mist coats food evenly.','Wide opening and detachable nozzle.'],note='Sturdy soda-lime glass.'),
 dict(headline='Less oil,<br>more control.',steps=['Fill the bottle through the wide opening.','Flip the cover switch to spray or pour.','Tilt to pour, or press to mist your food.','Detach the nozzle to clean it.'],note='Great for salads, roasts and air fryers.'),
 dict(headline='A host gift<br>under $30.',points=['From $25.99, down from $39.99.','No more drips or overdressing.','2-pack and set options too.'],note='Holiday cooking, made easy.'))
LB='Portable Electric Lunch Box – 304 Stainless Steel, Car & Home Use'
S+=car(f'{D}-e5','xmas-snow',[('lb3.jpg','center'),('lb2.jpg','center'),('lb6.jpg','center'),('lb5.jpg','center')],
 'Holiday Sale · Kitchen','A hot meal<br>wherever you go.',LB,'$79.99 CAD','$95.99','Save $16',
 dict(headline='No microwave<br>needed.',body='An 80W stainless steel lunch box that heats your food evenly at work, in the car or at home.',points=['Car 12-24V or household 110-220V power.','Food-grade 304 stainless steel liner.','1.6 to 2.0 L, room for a full meal.'],note='Dry-heat protection shuts it off safely.'),
 dict(headline='Plug in,<br>heat up.',steps=['Pack your meal in the stainless liner.','Close the lid and latch it.','Plug into the car or a wall outlet.','Lift out the liner to clean it after.'],note='237 x 170 x 125 mm, fits most bags.'),
 dict(headline='Warm lunches<br>all year.',points=['$79.99, down from $95.99.','Saves money on takeout.','Dark blue, peacock blue or sky blue.'],note='A gift they use every workday.'))
S+=single(f'{D}-s3.png','xmas-ginger','pp3.jpg','center','Holiday gift idea','A pearl that says forever.','Pearl & Plaque Harmony Necklace','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
