from mk import *
D='dec22h'
S=[]
PN='Portable Pet Nest Warm Dog & Cat Bed with Semi-Enclosed Design'
S+=car(f'{D}-e1','xmas-fire',[('pn4.jpg','center'),('pn0.jpg','center'),('pn4.jpg','center'),('pn0.jpg','center')],
 'Holiday Sale · Pet Space','A cozy den<br>for winter naps.',PN,'From $50.99 CAD','$75.99','Save $25',
 dict(headline='Warm, safe<br>and all theirs.',body='A semi-enclosed plush nest that gives small dogs and cats a private, warm spot to curl up.',points=['Soft striped plush keeps pets warm.','Semi-enclosed walls feel safe and den-like.','Moisture-resistant base protects floors.'],note='Pink, gray or brown, sizes M and L.'),
 dict(headline='Set it up<br>in seconds.',steps=['Pick M (under 10 lbs) or L (under 20 lbs).','Place it in a quiet, warm corner.','Let your pet explore and settle in.','Shake out or wipe down to clean.'],note='Light enough to take on trips.'),
 dict(headline='The gift they<br>nap in daily.',points=['From $50.99, down from $75.99.','Portable, moves room to room.','Works for both dogs and cats.'],note='When in doubt, size up.'))
CR='Creamsicle Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('cr0.jpg','center'),('cr2.jpg','center'),('cr3.jpg','center'),('cr4.jpg','center')],
 'Holiday Sale · Lip Care','Orange creamsicle<br>for your lips.',CR,'From $7.00 CAD',None,None,
 dict(headline='Zesty, creamy<br>and caring.',body="A Lowen's EWG Verified lip balm with blood orange and vanilla, inspired by the classic creamsicle.",points=['Organic fair-trade shea butter and beeswax.','Vegetable hyaluronic acid to hydrate.','Cruelty free, naturally flavoured.'],note="Made by Lowen's Natural Skincare."),
 dict(headline='Swipe on,<br>smile.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and in cold air.','Keep it under 40°C so it stays firm.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='A sweet treat<br>for stockings.',points=['$7.00 to $10.00 a tube.','A summer flavour for winter lips.','An easy add-on gift for anyone.'],note='Grab two, keep one.'))
S+=single(f'{D}-s1.png','xmas-gifts','hs20.jpg','center','Holiday gift idea','A heart for the one you love.','Heartstrings Charm Necklace','$39.00 CAD')
EX='Exosome Skin Repair Serum'
S+=car(f'{D}-e3','xmas-snow',[('ex0.png','center'),('ex1.png','left center'),('ex0.png','center'),('ex3.png','left center')],
 'Holiday Sale · Skin Care','Repair, firm<br>and glow.',EX,'$82.00 CAD',None,None,
 dict(headline='A reset<br>for winter skin.',body='A regenerative serum with plant-based exosomes, ceramides and hyaluronic acid that hydrates and restores radiance.',points=['Deeply hydrates and locks in moisture.','Supports a stronger skin barrier.','Smoother, more radiant-looking skin.'],note='30 ml by Di Morelli Skin Care.'),
 dict(kicker='How to use',headline='Layer it<br>like a pro.',steps=['Cleanse, then apply your vitamin C.','Press in the Exosome serum.','Follow with eye cream and moisturizer.','Finish with SPF in the daytime.'],note='Save this layering order.'),
 dict(headline='Glow worth<br>gifting.',points=['$82.00 for a 30 ml bottle.','For dry, sensitive or dull skin.','Exosomes, ceramides and HA in one.'],note='Holiday skin, restored.'))
S+=single(f'{D}-s2.png','xmas-fire','vs2.jpg','center','Holiday Sale · Lip Care','Soft, plump, kissable lips.','peptide lip glaze - vanilla softee','$25.00 CAD')
AP='Airtight Pantry Food Storage Containers – Kitchen Organizer in 5 Sizes (460ml to 1800ml)'
S+=car(f'{D}-e4','xmas-gifts',[('ap0.jpg','center'),('ap4.jpg','center'),('ap3.jpg','center'),('ap5.jpg','center')],
 'Holiday Sale · Kitchen','A pantry ready<br>for baking season.',AP,'From $25.99 CAD','$34.99','Save $9',
 dict(headline='Fresh, tidy<br>and sealed.',body='Stackable airtight containers that keep flour, sugar, coffee and pasta fresh and your shelves neat.',points=['Airtight seal locks out air and moisture.','Flat lids stack to save shelf space.','Five sizes, black or white lids.'],note='Smooth inside, rinses clean.'),
 dict(headline='Organize<br>in an afternoon.',steps=['Pick sizes: 460 ml for spices up to 1800 ml.','Fill with your dry goods.','Press the lid down to seal.','Stack them on the shelf by size.'],note='700 ml fits coffee, tea or dried fruit.'),
 dict(headline='Calm kitchen,<br>calm mind.',points=['From $25.99, down from $34.99.','No more half-open bags.','A practical gift for the home cook.'],note='Holiday baking, sorted.'))
WT='NFC Earphone Smart Watch Two-in-one Sitting Heart Rate Health Monitoring Multi-Language Support Smart Watch'
S+=car(f'{D}-e5','xmas-snow',[('wt0.jpg','center'),('wt1.jpg','center'),('wt3.jpg','center'),('wt2.jpg','center')],
 'Holiday Sale · Digital Health','Earbuds hide<br>inside the watch.',WT,'From $81.99 CAD','$91.99','Save $10',
 dict(headline='Two gadgets,<br>one wrist.',body='A smart watch with Bluetooth earbuds stored inside, for calls, music and daily health tracking.',points=['TWS Bluetooth earbuds for calls.','Heart rate, sleep and step tracking.','Messages, weather, NFC and alarms.'],note='Sitting reminders keep you moving.'),
 dict(headline='Pair and go.',steps=['Charge the watch with the included cable.','Pair it with the app on your phone.','Pop out the earbuds to take a call.','Turn on message and sitting reminders.'],note='Battery lasts up to 7 days.'),
 dict(headline='A gift that<br>does it all.',points=['From $81.99, down from $91.99.','No more lost earbud cases.','Orange, black or steel band styles.'],note='Supports many languages.'))
S+=single(f'{D}-s3.png','xmas-ginger','ge20.jpg','center','Holiday gift idea','Golden petals for her wrist.','Golden Embrace Bracelet','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
