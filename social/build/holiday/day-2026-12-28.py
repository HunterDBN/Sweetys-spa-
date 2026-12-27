from mk import *
D='dec28h'
S=[]
PD='Smart Cat Litter Box Pet Deodorizer Pet Air Purifier'
S+=car(f'{D}-e1','xmas-snow',[('pd0.jpg','center'),('pd9c.jpg','center'),('pd3c.jpg','center'),('pd10.jpg','center')],
 'Holiday Sale · Pet Space','A fresher home,<br>a happy cat.',PD,'$50.99 CAD','$75.99','Save $25',
 dict(headline='Small device,<br>fresher corner.',body='A compact deodorizer that sits near the litter box and helps keep odours down.',points=['Infrared sensor notices your cat.','No added fragrance.','Rechargeable by USB.'],note='Only about 10 cm long.'),
 dict(headline='Set it up in<br>four steps.',steps=['Charge it fully by USB.','Place it just above the litter box.','Switch it on and let it sense.','Recharge about every 3 days.'],note='Keep scooping daily too.'),
 dict(headline='Guests notice<br>the tree instead.',points=['$50.99, down from $75.99.','Suits open or enclosed boxes.','Tiny, white and easy to ignore.'],note='Deodorizer only, litter box not included.'))
for x in S[-4:-1]: x.pop('was',None)  # keep the price pill inside its small card
LG='peptide lip glaze - the OG'
S+=car(f'{D}-e2','xmas-gifts',[('lg2.jpg','center 42%'),('lg0.jpg','center'),('lg1.jpg','center'),('lg3.jpg','center')],
 'New Year Glow · Lip Care','Midnight-ready<br>lips.',LG,'$25.00 CAD',None,None,
 dict(headline='Gloss that<br>cares back.',body='A lip glaze made with shea butter, squalane, glycerin and peptides.',points=['Shea butter helps fend off dryness.','Squalane keeps lips soft and smooth.','Glycerin draws in moisture.'],note='Soft, hydrated, kissable.'),
 dict(headline='How to wear it,<br>your way.',steps=['Start with clean, dry lips.','Squeeze out a small amount.','Glide it across both lips.','Reapply whenever you like.'],note='Lovely over lip liner too.'),
 dict(headline='One tube,<br>every pocket.',points=['$25 for care and shine in one.','Leaping Bunny certified and vegan.','No parabens or sulfates.'],note='Speak kindly, starting with you.'))
S+=single(f'{D}-s1.png','xmas-gifts','be2.jpg','center','A set for the big night','Gold for the countdown.','Bark Elegance Jewelry Set','$49.00 CAD')
LM='lunar milk moisturizer'
S+=car(f'{D}-e3','xmas-snow',[('lm2.jpg','center 48%'),('lm0.jpg','center'),('lm3.jpg','center'),('lm4.jpg','center')],
 'Winter Skin · Skin Care','Moonlit skin,<br>all winter.',LM,'$39.50 CAD',None,None,
 dict(headline='Hydration<br>with a glow.',body='A daily cream that helps skin feel soft, plump and looked after.',points=['Glycerin draws in moisture.','Sea buckthorn oil nourishes.','Niacinamide for an even look.'],note='Made for all skin types.'),
 dict(headline='How to use it,<br>step by step.',steps=['Wash your face, then tone.','Apply your serum.','Squeeze a quarter-sized amount.','Gently rub into your skin.'],note='New to it? Do a patch test first.'),
 dict(headline='The last step<br>you will love.',points=['$39.50 for a daily staple.','Leaping Bunny certified and vegan.','No parabens or sulfates.'],note='End the day gently.'))
S+=single(f'{D}-s2.png','xmas-snow','zb2.jpg','center 80%','A little winter sparkle','Bloom into the new year.','Zircon Blossom Pendant Necklace','$39.00 CAD')
BV='Refrigerator Beverage Storage Box Double-layer Self-rolling Kitchen Storage Rack'
S+=car(f'{D}-e4','xmas-ginger',[('bv6.jpg','center'),('bv5.jpg','center'),('bv4.jpg','center'),('bv0.jpg','center')],
 'Holiday Sale · Kitchen','Party fridge,<br>sorted.',BV,'From $50.99 CAD','$76.99','Save $26',
 dict(headline='Grab one, the<br>next rolls in.',body='A clear drink rack that uses gravity to bring the next can to the front.',points=['Holds up to 10 cans per layer.','Food safe, BPA-free PET.','Small, large or double layer.'],note='See what is left at a glance.'),
 dict(headline='Fridge reset in<br>four steps.',steps=['Clear and wipe one shelf.','Set the rack on the shelf.','Fill the top layer with cans.','Take one and the next rolls down.'],note='Hand wash with warm, soapy water.'),
 dict(headline='Hosting feels<br>lighter now.',points=['From $50.99, down from $76.99.','Works in pantries and cabinets.','Ready before guests arrive.'],note='Less searching, more celebrating.'))
for x in S[-4:-1]: x.pop('was',None)
AB='Ab Wheel Roller with Knee Pad for Core & Abs Workout'
S+=car(f'{D}-e5','xmas-gifts',[('ab1.jpg','center'),('ab2c.jpg','center'),('ab6c.jpg','center'),('ab7c.jpg','center')],
 'Holiday Sale · Home Fitness','Roll into a<br>stronger year.',AB,'$54.99 CAD','$77.99','Save $23',
 dict(headline='One wheel,<br>whole core.',body='A quiet ab roller that works your core, shoulders and arms in one motion.',points=['Knee pad is included.','Foam handles for a secure hold.','Steel core for daily use.'],note='In six colours.'),
 dict(headline='Your first<br>rollout.',steps=['Kneel on the pad, hands on grips.','Brace your core, back flat.','Roll forward a short distance.','Pull back slowly. Try 5 reps.'],note='Start short. Build from there.'),
 dict(headline='Small habit,<br>big start.',points=['$54.99, down from $77.99.','Just 820 g, stores under a bed.','For beginners and pros alike.'],note='Five reps still count.'))
for x in S[-4:-1]: x.pop('was',None)
S+=single(f'{D}-s3.png','xmas-fire','se0.jpg','center','Handmade in Montreal','A little moonlight to wear.','Collier en pierres de Labradorite | SÉLÉNÉ','$75.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
