from mk import *
D='dec19h'
S=[]
KC='Costumed Picture Pet Memo Keyring Keychain'
S+=car(f'{D}-e1','xmas-fire',[('kc4.jpg','center'),('kc1.jpg','center'),('kc2.jpg','center'),('kc0.jpg','center')],
 'Holiday Sale · Pet Space','Their face,<br>on your keys.',KC,'$51.99 CAD','$78.99','Save $27',
 dict(headline='A keepsake<br>made from a photo.',body='A custom photo keychain made from a picture of your pet, a personal and lasting gift.',points=['Add a name, date or words on the back.','Circle, heart or cut-out shape styles.','A gentle way to remember a pet who has passed.'],note='A keepsake for every pet lover.'),
 dict(headline='Made just<br>for you.',steps=['Choose your keychain style.','Leave the name, date or words for the back.','Check out, then send your pet\'s photo.','Clip it to your keys and smile.'],note='No note means a blank back.'),
 dict(headline='A gift they<br>will never lose.',points=['$51.99, down from $78.99.','One of a kind, made from your photo.','Carried every day, not tucked in a drawer.'],note='Love, on a keyring.'))
MD='Iced Mini Doughnut Lip Balm'
S+=car(f'{D}-e2','xmas-ginger',[('md2.jpg','center'),('md0.jpg','center'),('md1.jpg','center'),('md3.jpg','center')],
 'Holiday Sale · Lip Care','A sweet treat<br>for your lips.',MD,'From $7.00 CAD',None,None,
 dict(headline='Mini doughnut,<br>soft lips.',body="Lowen's EWG Verified balm with a sweet, nostalgic mini doughnut flavour.",points=['Beeswax and organic cold pressed canola oil.','Fair-trade shea butter and vegetable hyaluronic acid.','Cruelty free.'],note='Inspired by the Calgary Stampede Midway.'),
 dict(headline='Swipe on,<br>stay soft.',steps=['Push up the balm in its tube.','Glide it over clean, dry lips.','Reapply after meals and in cold air.','Keep it under 40°C so it stays firm.'],note='10 g paperboard tube or 4.5 g plastic tube.'),
 dict(headline='Sweet gift,<br>tiny price.',points=['$7.00 to $10.00 a tube.','Ingredients you can actually read.','The stocking stuffer everyone reaches for.'],note='Grab one for you too.'))
S+=single(f'{D}-s1.png','xmas-gifts','ph2.jpg','center','Holiday gift idea','A golden heart to hold on to.','Peach Heart Clasp Bracelet','$39.00 CAD')
DM='Dual-End Dumpling Mold: Easy Kitchen Tool'
S+=car(f'{D}-e3','xmas-snow',[('dm1.jpg','center'),('dm0.jpg','center'),('dm6.jpg','center'),('dm5.jpg','center')],
 'Holiday Sale · Kitchen','Two dumplings,<br>one press.',DM,'$51.99 CAD','$77.99','Save $26',
 dict(headline='Perfect folds,<br>no skill needed.',body='A dumpling mold that wraps two dumplings at a time with one simple press.',points=['304 stainless steel and PP, built to last.','Anti-slip rubber base keeps it steady.','Easy to wash after every batch.']),
 dict(kicker='How to use',headline='Press, pinch,<br>done.',steps=['Open the unlocking switch.','Lay a dumpling skin on each side.','Spoon your filling into the centre.','Press down, then lift out two dumplings.'],note='Save this for your next dumpling night.'),
 dict(headline='Holiday dumpling<br>night, sorted.',points=['$51.99, down from $77.99.','Twice the dumplings in half the time.','Fun for the whole family to use.'],note='More time at the table.'))
S+=single(f'{D}-s2.png','xmas-fire','ff1.jpg','center','Holiday Sale · Sips & Pantry','Wild forest flavour in a shake.','Forest Forage Shaker','$24.00 CAD')
SH="Best Smart Digital Men's 5 in 1 Electric USB Rechargeable Super Shaver"
S+=car(f'{D}-e4','xmas-gifts',[('sh0.jpg','center'),('sh2.jpg','center'),('sh1.jpg','center'),('sh4.jpg','center')],
 'Holiday Sale · Gifts for Him','The gift for<br>the beard guy.',SH,'$67.99 CAD','$96.99','Save $29',
 dict(headline='Five in one,<br>one charge.',body='A rechargeable shaver with a floating six cutter head that keeps beards in check.',points=['About 60 minutes of use per charge.','USB charging with a red-to-green light.','Whole body washes under water.']),
 dict(headline='Shave, rinse,<br>recharge.',steps=['Charge by USB until the light turns green.','Glide the floating heads over your skin.','Flip open the cutter head to clean it.','Rinse the whole shaver under water.'],note='Works on 110V to 240V worldwide.'),
 dict(headline='Under his tree<br>for under $70.',points=['$67.99, down from $96.99.','Non-slip body that is easy to grip.','Travel ready with universal voltage.'],note='Smooth mornings into the new year.'))
TB='Pure Tallow Balm Bundles – Trios & Duos for Glowing Skin'
S+=car(f'{D}-e5','xmas-snow',[('tb1.jpg','center'),('tb5.jpg','center'),('tb3.jpg','center'),('tb11.jpg','center')],
 'Holiday Sale · Balms','A trio of glow<br>for winter skin.',TB,'From $33.00 CAD',None,None,
 dict(headline='Tallow plus<br>botanicals.',body='Duos and trios of grass-fed tallow balm blended with wildcrafted and organic botanicals.',points=['Sacred Rest: lavender, frankincense, chamomile.','Radiant Revival: neroli, rose absolute, rosemary.','Pure Unscented 3-pack for sensitive skin.'],note='Nine bundles to choose from.'),
 dict(headline='A little goes<br>a long way.',steps=['Pick the bundle that suits your routine.','Warm a small amount between your fingertips.','Massage into clean skin, morning or night.','Store in a cool, dark, dry place.'],note='No water content, so it keeps for ages.'),
 dict(headline='Self-care,<br>wrapped up.',points=['Bundles from $33.00.','Made for dry Canadian winters.','A ready-made gift set for her.'],note='Glow into the new year.'))
S+=single(f'{D}-s3.png','xmas-gifts','dc0.jpg','center','Holiday gift idea','Two circles, one forever.','Timeless Double Circle Necklace','$39.00 CAD')
json.dump(S,open(f'/tmp/h/spec-{D}.json','w'),indent=1,ensure_ascii=False)
print(len(S))
