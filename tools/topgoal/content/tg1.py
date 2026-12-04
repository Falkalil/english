"""Top Goal 1 — Student's Book (+ Workbook) — Part 1 (الفصل الدراسي الأول): Welcome + Units 1–4.
النصوص منقولة من صفحات الكتاب. الصفحة في PDF = المطبوعة + 4. لا تسجيلاتَ مرفقة: نطقٌ عصبيٌّ طبيعيّ مولَّد مسبقًا مع التحكّم في السرعة."""
from tgcommon import *

META = dict(
    title='Top Goal 1 – الإنجليزي – الفصل الدراسي الأول', short='Top Goal 1',
    sub='Student’s Book + Workbook · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='Top Goal 1 · الفصل الأوّل',
    name='Top Goal 1', badge='1', off=4, abcId='vocab',
    intro='قراءةٌ صوتيّةٌ هادئةٌ بأصواتٍ طبيعيّة (مع التحكّم في السرعة) للأناشيدِ والقصصِ والحوارات، ومفرداتُ كلِّ وحدةٍ بنطقِها ومعناها، وقواعدُ وأنشطةٌ وألعاب — كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['cousin', 'chatty', 'sweep the floor', 'laugh', 'carefully', 'vlogging'], creditTop=43.5, creditColor='#1d7f6e')

CAST = {
    'Photographer': ['Photographer', '#2a6f97', 'Lb', '📸'], 'Uncle Tom': ['Uncle Tom', '#c0571a', 'M', '👨'], 'Mom': ['Mom', '#b0407a', 'F', '👩'],
    'John': ['John', '#1a74b8', 'b1', '👦'], 'Grandpa': ['Grandpa', '#6b5b3e', 'b2', '👴'], 'Melanie': ['Melanie', '#e07a1a', 'g1', '👧'],
    'Aunt Sally': ['Aunt Sally', '#2a9d8f', 'g2', '👩‍🦰'], 'Dad': ['Dad', '#3a5a8a', 'T', '👨‍🦱'],
    'A': ['Student A', '#1a74b8', 'b1', '🙋‍♂️'], 'B': ['Student B', '#c03a8a', 'g1', '🙋‍♀️'],
}

V = {
 'W': W('afraid|خائف|😨; brilliant|رائع جدًّا|✨; dangerous|خطير|⚠️; different|مختلف|🔀; exciting|مثير|🎢; naughty|مشاغب|😜; terrible|فظيع|😖; surprised|مندهش|😮; excellent|ممتاز|🏅; beautiful|جميل|🌺; celebrate|يحتفل|🎉; celebration|احتفال|🎊'),
 'Wn': W('first|الأوّل|t:1st; second|الثاني|t:2nd; third|الثالث|t:3rd; fourth|الرابع|t:4th; tenth|العاشر|t:10th; twelfth|الثاني عشر|t:12th; thirteenth|الثالث عشر|t:13th; sixteenth|السادس عشر|t:16th; eighteenth|الثامن عشر|t:18th; twentieth|العشرون|t:20th'),
 '1a': W('family|عائلة|👨‍👩‍👧‍👦; parents|الوالدان|👫; aunt|عمّة / خالة|👩; uncle|عمّ / خال|👨; cousin|ابن العمّ / الخال|🧒; son|ابن|👦; daughter|ابنة|👧; grandson|حفيد|👶; granddaughter|حفيدة|🎀; grandparents|الأجداد|👴; grown-ups|الكبار / البالغون|🧑‍🤝‍🧑'),
 '1d': W('lazy|كسول|🦥; strong|قويّ|💪; kind|لطيف / طيّب|💗; helpful|متعاون|🤲; weak|ضعيف|🥀; chatty|كثير الكلام|💬; shy|خجول|🙈; tired|متعب|😴'),
 '2a': W('wake up|يستيقظ|⏰; get up|ينهض من السرير|🛏️; get dressed|يرتدي ملابسه|👕; get undressed|يخلع ملابسه|🧺; catch the bus|يلحق بالحافلة|🚏; get on the bus|يصعد إلى الحافلة|🚌; get off the bus|ينزل من الحافلة|🚶; ride on the bus|يركب الحافلة|🚍; comic book|مجلّة مصوّرة|📕; leaves|أوراق الشجر|🍂; trash can|سلّة المهملات|🗑️'),
 '2d': W('set the table|يُعِدّ المائدة|🍽️; sweep the floor|يكنس الأرض|🧹; take out the trash|يُخرِج القمامة|🚮; make the bed|يرتّب السرير|🛏️; clear the table|يرفع الأطباق عن المائدة|🧽; wash the dishes|يغسل الأطباق|🫧; cut the grass|يقصّ العشب|🌱; feed the animals|يُطعِم الحيوانات|🐔'),
 '3a': W('call|يتّصل|📞; carry|يحمل|📦; climb|يتسلّق|🧗; cry|يبكي|😢; drop|يُسقِط|⬇️; dream|يحلم|💭; jump rope|يقفز بالحبل|🪢; laugh|يضحك|😂; prefer|يفضّل|👍; score|يسجّل هدفًا|⚽; shout|يصرخ|📣; wait|ينتظر|⏳'),
 '3d': W('e-mail|يرسل بريدًا إلكترونيًّا|📧; fix|يُصلِح|🔧; invite|يدعو|💌; need|يحتاج|❗; plant|يزرع|🌷; rob|يسرق|🦹; stop|يتوقّف|🛑; water|يسقي|💧'),
 '4a': W('catch the ball|يلتقط الكرة|🏐; dress up|يتنكّر / يرتدي أزياء|🎭; go shopping|يذهب للتسوّق|🛍️; hide|يختبئ|🙈; inside|في الداخل|🏠; outside|في الخارج|🌳; make a model|يصنع مجسّمًا|✈️; play board games|يلعب ألعاب الطاولة|🎲; play video games|يلعب ألعاب الفيديو|🎮; take photos|يلتقط صورًا|📷; texting|كتابة الرسائل النصّية|📱; vlogging|التدوين بالفيديو|📹'),
 '4d': W('badly|بشكلٍ سيّئ|👎; carefully|بحذر|🧐; happily|بسعادة|😊; loudly|بصوتٍ عالٍ|🔊; luckily|لحسن الحظ|🍀; quickly|بسرعة|⚡; quietly|بهدوء|🤫; slowly|ببطء|🐢'),
}

def U0():
    ut = 'Welcome!'
    return [
        lesson('w1', 'Welcome Back!', 'أهلًا بعودتك', (4, 7), unit_t=ut, badge='👋', cast=CAST, wbp=(120, 121), learn=[
            chant('Back to School Celebration', ['We’re back at school, back at school.', 'Here we go again.', 'We’re happy to be here!', 'The All Sorts are here, back at school, back at school.', 'Hello! Hello!', 'We have new notebooks, pens, and backpacks, too!', 'What about you?', 'Get your things and come with us!', 'We all enjoy school!', 'We can make new friends and see old ones, too!', 'What about you?', 'Laugh and learn with our teachers in our beautiful and special school!'], page=5, h='Listen and read. Then chant.', ar='استمعْ واقرأْ ثم أنشِد'),
            words(V['W'], page=6, h='Read, look, and match. Then listen and say.', ar='المفردات: استمعْ وقُل'),
            words(V['Wn'], page=6, h='Ordinal numbers: listen, point, and say.', ar='الأعدادُ الترتيبيّة'),
        ], practice=[
            blank([['My little brother is very', '.', 'naughty', ['naughty', 'afraid', 'exciting']], ['I don’t like the taste of cheese. It’s', '.', 'terrible', ['terrible', 'surprised', 'brilliant']], ['I got ten presents from my friends! I was happy and', '.', 'surprised', ['surprised', 'terrible', 'dangerous']], ['There was a shark near me when I was in the water. I was', '.', 'afraid', ['afraid', 'naughty', 'different']], ['When I go on vacation, I think it’s', '.', 'exciting', ['exciting', 'terrible', 'afraid']]], page=7, h='Read and write.', ar='اقرأْ وأكمل'),
            match(['1st', '2nd', '3rd', '4th', '7th', '13th', '16th', '20th'], ['first', 'second', 'third', 'fourth', 'seventh', 'thirteenth', 'sixteenth', 'twentieth'], page=6, h='Look, read, and match.', ar='صِلِ الرقمَ بالعددِ الترتيبيّ', sayL=['first', 'second', 'third', 'fourth', 'seventh', 'thirteenth', 'sixteenth', 'twentieth']),
        ], auto=True),
        lesson('w2', 'Do You Remember?', 'هل تتذكّر؟', (8, 9), unit_t=ut, badge='🔁', cast=CAST, wbp=(122, 123), learn=[
            grammar(['She has longer hair than me.', 'I think she is the tallest girl in our class.', 'My dad often makes dinner.', 'Sunday was the back to school celebration day!'], page=8, note='صيغتا المقارنة والتفضيل · ظروفُ التكرار · was / were'),
        ], practice=[
            blank([['She has', 'hair than me.', 'longer', ['longer', 'longest', 'long']], ['I think she is the', 'girl in our class.', 'tallest', ['tallest', 'taller', 'tall']], ['She is the', 'person I know.', 'nicest', ['nicest', 'nicer', 'nice']], ['Our class is the', 'in our school. There are 30 students!', 'biggest', ['biggest', 'bigger', 'smaller']], ['Math is', 'than geography or history.', 'more difficult', ['more difficult', 'most difficult', 'difficult']], ['She is', 'at math than me.', 'better', ['better', 'best', 'good']]], page=8, h='Look, read, and complete.', ar='أكملْ بصيغةِ المقارنةِ أو التفضيل'),
            ordr(['We sometimes have celebrations at school.', 'Adel never does his homework in the park.', 'I always have art class on Tuesday mornings.'], page=9, h='Order the words to make sentences.', ar='رتِّبِ الكلمات'),
            mcq([['We ___ happy at the celebration.', ['were', 'was'], 0], ['The celebration ___ in the classroom.', ['wasn’t', 'weren’t'], 0], ['There ___ three young musicians.', ['were', 'was'], 0], ['Our parents ___ at the celebration because they were at work.', ['weren’t', 'wasn’t'], 0]], page=9, h='Complete with was/wasn’t or were/weren’t.', ar='was أم were؟'),
        ]),
    ]

UT = {1: 'Unit 1 · Family Events', 2: 'Unit 2 · Chores', 3: 'Unit 3 · Stories', 4: 'Unit 4 · After-School Fun'}

def U1():
    return unit(1, 10, 124, UT[1], CAST, {
        'a': dict(learn=[
            words(V['1a'], page=10, h='Look, listen, and complete. Listen, point, and say.', ar='مفرداتُ العائلة'),
            chant('Families', ['Families, families. We all have families.', 'Families are the ones we love and care about!', 'We love our grandma, grandpa, mom, and dad,', 'aunts and uncles, this is true!', 'We love our sons and daughters, and our friends, this is true!', 'And we love our grandsons and granddaughters, too!', 'Families, families. We all have families.', 'Families are the ones we love and care about!'], page=11, h='Read the poem and circle the family members.', ar='اقرأِ القصيدة'),
            grammar(['How often do you walk in the park? I usually walk after school.', 'How often does it happen with cats? Very rarely.', 'always 100% · usually 75% · sometimes 40% · rarely 10% · never 0%'], page=12),
        ], practice=[
            mcq([['How often ___ you see your cousins?', ['do', 'does'], 0], ['How often ___ your aunt give you presents?', ['does', 'do'], 0], ['How often ___ you visit your grandparents?', ['do', 'does'], 0], ['How often ___ your parents take your cat to the vet?', ['do', 'does'], 0], ['How often ___ your father have dinner with your uncle?', ['does', 'do'], 0]], page=13, h='Read and choose the correct words.', ar='do أم does؟'),
            ordr(['How often does your sister go cycling?', 'How often do you walk in the park?', 'How often does your uncle play football?', 'How often does your dad cook?'], page=13, h='Reorder the words to make questions.', ar='رتِّبِ الكلماتِ لتكوِّنَ سؤالًا'),
            blank([['This is my mom and dad. They are my', '.', 'parents', ['parents', 'cousins', 'uncles']], ['This isn’t my dad. It’s his brother, my', '.', 'uncle', ['uncle', 'aunt', 'son']], ['My aunt has two kids. Her son and her', '.', 'daughter', ['daughter', 'uncle', 'grandson']]], page=11, h='Look and write.', ar='أكمل'),
        ]),
        'b': dict(learn=[
            dialog([['Photographer', 'How often do you take family pictures?'], ['Uncle Tom', 'We always take family pictures for vacations and celebrations.'], ['Photographer', 'OK, let’s take this photo. Everyone! Please stand in the circle!'], ['Mom', 'Children, come on.'], ['Photographer', 'OK. Grown-ups, you stand here. Kids, you stay near your grandparents.'], ['John', 'Where’s dad? He’s late!'], ['Mom', 'He’s rarely late. Can we wait for him?'], ['Photographer', 'Sorry, I don’t have time.'], ['Grandpa', 'It’s a family photo. We can wait for him!'], ['Photographer', 'Do you want the parrot in the photo?'], ['Uncle Tom', 'Yes, please. And the kitten, too.'], ['Melanie', 'And my rabbit!'], ['Grandpa', 'We want to be near the front, too, with our grandchildren!'], ['John', 'Grandpa, you can stand here, near all your grandsons and granddaughters!'], ['Photographer', 'Where do you want the animals in the photo?'], ['Aunt Sally', 'At the front!'], ['Dad', 'Hi, everybody! Sorry, I’m late, but I’m here.'], ['Uncle Tom', 'OK, picture time!'], ['Photographer', 'Don’t move. Smile!']], page=14, h='Listen, read, and choose the correct answer.', ar='استمعْ إلى القصةِ بأصواتِ شخصيّاتِها', title='The Family Photo'),
        ], practice=[
            mcq([['The family ___ takes photos.', ['usually', 'never'], 0], ['Dad is ___ late.', ['rarely', 'always'], 0], ['The photographer ___ time.', ['doesn’t have', 'has'], 0], ['The family pets ___ be in the photo.', ['can', 'can’t'], 0], ['Grandpa wants to be next to his …', ['granddaughters and grandsons', 'daughter and son'], 0]], page=14, h='Choose the correct answer.', ar='اخترِ الإجابةَ الصحيحة'),
        ], auto=False),
        'c': dict(learn=[
            dialog([['A', 'How often do you go to the beach with your parents?'], ['B', 'I sometimes go on the weekend.']], page=15, h='Ask and answer with a partner.', ar='اسألْ زميلَك وأجِب'),
            words(W('cycling|ركوب الدرّاجة|🚴; fishing|صيد السمك|🎣; running|الجري|🏃; the beach|الشاطئ|🏖️; the movie theater|السينما|🎬; the park|الحديقة|🌳'), page=15, h='Activities', ar='أنشطة'),
        ], practice=[
            write(prompt='How often do you … with your family?', ideas=['I always', 'I usually', 'I sometimes', 'I rarely', 'I never'], model='I sometimes go to the beach with my parents.', page=15, h='Write about you.', ar='اكتبْ عن نفسِك'),
        ]),
        'd': dict(learn=[
            words(V['1d'], page=16, h='Listen, look, and number. Listen, point, and say.', ar='صفاتُ الأشخاص'),
            grammar(['Whose dress was it? It was mine. (I)', 'It was yours. (you) · It was hers. (she) · It was his. (he)', 'It wasn’t ours. (we) · It was theirs. (they)'], page=17, note='ضمائرُ الملكيّة بعد Whose'),
        ], practice=[
            blank([['My aunt is not strong. She is', '.', 'weak', ['weak', 'kind', 'shy']], ['Lucy likes to talk a lot. She is', '.', 'chatty', ['chatty', 'shy', 'weak']], ['My mom is very nice and polite. She is', '.', 'kind', ['kind', 'lazy', 'chatty']], ['My sister loves to help. She is', '.', 'helpful', ['helpful', 'weak', 'tired']], ['My cousin doesn’t talk a lot. He is', '.', 'shy', ['shy', 'chatty', 'strong']]], page=16, h='Read and complete.', ar='اقرأْ وأكمل'),
            blank([['Is this your bag? No, it isn’t', '.', 'mine', ['mine', 'my', 'me']], ['Can I borrow that pen? Ask Saeed. It’s', '.', 'his', ['his', 'he', 'hers']], ['Whose new bike is that? I think it’s Rana’s. Yes, it’s', '.', 'hers', ['hers', 'her', 'his']], ['I think those are my books! No, they aren’t', '. They are Maha’s and Fatima’s.', 'yours', ['yours', 'your', 'mine']], ['Are you sure? Yes, the books are', '!', 'theirs', ['theirs', 'their', 'ours']]], page=17, h='Read and complete.', ar='أكملْ بضميرِ الملكيّة'),
        ]),
        'e': dict(learn=[
            read('My Favorite Photo', ['My favorite photo is of my family in the park. We often take photos in the park, but this photo is special.', 'You can see my parents. They’re having a picnic. My two cousins are in the photo with their football. Well, I think it’s theirs; they always play with it in the park. I like them a lot. They’re kind and helpful!', 'How often do we go to the park? In the summer, we always go to the park! We sometimes think the park is ours, and the footballs are, too!', 'My aunt and uncle are in the photo, too. My Aunty Maha is very chatty, and she’s talking to a woman. My Uncle Jeff is sitting in a little boat fishing, but it’s not his. I think it’s a friend’s boat.', 'My sister is sitting behind my grandpa. She’s reading a book. She’s not very chatty and a bit shy. My granny is with my little sister, her youngest granddaughter.', 'You can see me in the photo. I’m eating ice cream. All my family is in the photo, and I love it!'], page=18, h='Read and listen.', ar='اقرأْ واستمعْ'),
        ], practice=[
            tf([['In the photo, Mom and Dad are having a picnic.', True], ['There are three cousins playing with a football.', False, 'There are two cousins.'], ['Uncle Jeff is fishing in a boat.', True], ['The boat is his.', False, 'It’s a friend’s boat.'], ['Aunt Maha is talking to a little boy.', False, 'She’s talking to a woman.'], ['Grandma is with her son.', False, 'She is with her youngest granddaughter.']], page=18, h='Read and write T (true) or F (false).', ar='صحيحة أم خطأ؟'),
            match(['daddy', 'mommy', 'granny', 'grandpa'], ['father', 'mother', 'grandmother', 'grandfather'], page=19, h='Informal → formal', ar='صِلِ الكلمةَ غيرَ الرسميّة بالرسميّة'),
            write(prompt='Write about your family.', ideas=['My family is', 'I have', 'is very kind', 'We often'], page=19, h='Write about your family.', ar='اكتبْ عن عائلتِك'),
        ]),
        'f': dict(learn=[
            read('Diriyah', ['Diriyah, near to Riyadh, is a beautiful place, full of exciting and interesting things to see.', 'Diriyah is very important to us all because it tells us a lot about the amazing history of our country.', 'A visit to Diriyah is the perfect choice for a family trip. But be ready to walk a long way, as the place is huge!', 'When the work is finished, Diriyah is going to have nine different museums, four new metro stations, more than eight new parks, 31 new mosques, and 16 schools.'], page=20, h='Integrated Learning: Social Studies', ar='التعلّمُ المتكامل: الدرعيّة'),
        ], practice=[
            tf([['People don’t learn about history at Diriyah.', False], ['You can do a lot of walking at Diriyah.', True], ['They are not building new work places in Diriyah.', False], ['There are projects to attract tourists.', True], ['People are working on 16 new parks.', False, 'More than eight new parks (and 16 schools).']], page=20, h='Read and write T (true) or F (false).', ar='صحيحة أم خطأ؟'),
            mcq([['How many museums are they building in Diriyah?', ['nine', 'sixteen', 'four'], 0], ['Your mom and dad are your …', ['parents', 'cousins', 'grandparents'], 0], ['My dad’s brother is my …', ['uncle', 'cousin', 'son'], 0], ['Sabah likes to talk a lot. She is very …', ['chatty', 'shy', 'lazy'], 0], ['Which three pets are in the family photo on page 14?', ['a parrot, a kitten, and a rabbit', 'a dog, a cat, and a fish', 'a horse, a rabbit, and a bird'], 0]], page=21, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def U2():
    return unit(2, 22, 136, UT[2], CAST, {
        'a': dict(learn=[
            words(V['2a'], page=22, h='Listen, point, and say.', ar='مفرداتُ الروتين اليوميّ'),
            chant('Wake Up, Kid!', ['Wake up, kid! Come on, wake up!', 'Time to get out of bed!', 'Get up, get dressed, eat a big breakfast.', 'Catch your bus, that’s what I said!', 'I am running to the bus stop.', 'Hey, Mr. Bus Driver, can you wait?', 'I need to get on this bus,', 'But I am really late!', 'I’m sitting on the bus now! Finally! I feel OK!', 'I’m reading my new comic book.', 'It’s going to be a great day!'], page=23, h='Listen, read, and complete. Then chant.', ar='استمعْ واقرأْ وأنشِد'),
            grammar(['She reads comic books every day. (Simple Present)', 'She is reading a comic book now. (Present Progressive)', 'Do they visit their grandparents? · Are they visiting their grandparents now?'], page=24, note='المضارعُ البسيط للعاداتِ والروتين، والمضارعُ المستمرّ لما يحدثُ الآن'),
        ], practice=[
            mcq([['Fatima ___ to school by bus every day.', ['goes', 'is going'], 0], ['Omar ___ his favorite comic book now.', ['is reading', 'reads'], 0], ['Their mom always ___ them a ride.', ['gives', 'is giving'], 0], ['___ help your grandparents on weekends?', ['Do you', 'Are you'], 0], ['What ___ now?', ['are you doing', 'do you do'], 0], ['___ catch the bus to school every day?', ['Does she', 'Is she'], 0], ['What time ___ in the morning?', ['does he wake up', 'is he waking up'], 0], ['Asma ___ her homework now.', ['is not doing', 'does not do'], 0]], page=25, h='Read and choose the correct words.', ar='اخترِ الصحيح'),
        ]),
        'b': dict(learn=[
            read('Helping Alba’s Grandparents', ['Alba wakes up early and gets dressed. She meets her cousin Layla at the bus stop.', '“Hi, Layla. Thanks for coming with me to my grandparents’ today,” says Alba.', '“Of course. It’s important to help others,” answers Layla.', 'They catch the bus to Alba’s grandparents’ house.', 'Alba and Layla are at the grandparents’ house. They’re helping with chores.', '“Layla, I’m cleaning the kitchen windows. Can you wash the kitchen floor?” asks Grandma.', '“OK,” Layla says. “I always wash the floors at home.”', '“The bucket is in the cupboard,” says Alba’s grandma.', 'Alba is in the yard helping her grandpa. “Alba, can you please water the flowers?” Grandpa asks.', '“Yes, Grandpa,” Alba says. Alba waters the flowers. She then feeds the chickens. They’re very hungry.', '“Help, help!” Alba suddenly shouts.', '“Oh, no! Poor Alba! I’m coming to help you!” Grandpa yells.', '“I think they like Alba!” says Layla.'], page=26, h='Listen and read.', ar='استمعْ واقرأ'),
        ], practice=[
            tf([['Grandma and Grandpa are working in the kitchen.', False, 'Grandpa is working in the yard.'], ['Alba is helping Grandma.', False, 'Alba is helping Grandpa.'], ['Layla is helping Grandpa.', False, 'Layla is helping Grandma.'], ['Grandma is cleaning the windows.', True], ['Alba isn’t watering the flowers in the yard.', False], ['Alba doesn’t feed the chickens.', False, 'She feeds the chickens.']], page=26, h='Write T (true) or F (false).', ar='صحيحة أم خطأ؟'),
        ]),
        'c': dict(learn=[
            dialog([['A', 'What time do you get up?'], ['B', 'I get up every morning at seven o’clock.'], ['A', 'What do you do next?'], ['B', 'I get dressed and have breakfast.']], page=27, h='Tell your partner about your daily routine.', ar='تحدّثْ عن روتينِك اليوميّ'),
        ], practice=[
            write(prompt='Complete the day for you: get up · have breakfast · go to school · go to bed', ideas=['I get up every morning at', 'I have breakfast at', 'I go to school at', 'I go to bed at'], page=27, h='My daily routine', ar='روتيني اليوميّ'),
        ]),
        'd': dict(learn=[
            words(V['2d'], page=28, h='Listen and number. Listen, point, and say.', ar='الأعمالُ المنزليّة'),
            grammar(['Can I take out the trash, too? (offer)', 'Can you sweep the floor for me? (request)', 'Yes, I can. / No, I can’t.'], page=29, note='Can I…? للعرض، وCan you…? للطلب'),
        ], practice=[
            blank([['I usually', 'the floor.', 'sweep', ['sweep', 'feed', 'cut']], ['Then I', 'the beds.', 'make', ['make', 'wash', 'take']], ['I', 'the animals.', 'feed', ['feed', 'set', 'clear']], ['My brother', 'the grass.', 'cuts', ['cuts', 'makes', 'sweeps']], ['I always', 'the dishes for my grandma.', 'wash', ['wash', 'cut', 'feed']]], page=28, h='Read and complete the text.', ar='أكملِ النصّ'),
            ordr(['Can you help me wash my car?', 'Can I set the table for you?', 'Can your mom give me a ride to school?', 'Can I help you with your homework?'], page=29, h='Order the words to make questions.', ar='رتِّبِ الكلماتِ لتكوِّنَ سؤالًا'),
        ]),
        'e': dict(learn=[], practice=[
            mcq([['What time does Noura wake up?', ['at 6 a.m.', 'at 6:30 a.m.', 'at 9 a.m.'], 0], ['What time does Khalid wake up?', ['at 6:30 a.m.', 'at 6 a.m.', 'at 7 a.m.'], 0], ['How do Noura and her brother usually go to school?', ['They catch the bus.', 'Their dad drives them.', 'They walk.'], 0], ['What does Khalid do when he comes home?', ['He feeds the cats and sweeps the kitchen floor.', 'He plays video games.', 'He cuts the grass.'], 0], ['What time does Noura go to sleep?', ['at 9 p.m.', 'at 9:30 p.m.', 'at 7 p.m.'], 0]], page=30, h='Read and answer the questions.', ar='اقرأْ عن Noura وKhalid وأجِب'),
            sort(['action — فعل', 'thing — اسم'], [['My mom usually gives me a ride to school.', 1], ['I like to ride my bike after school.', 0], ['I need to buy more chicken feed.', 1], ['I always feed the chickens in the morning.', 0], ['There are a lot of leaves here!', 1], ['I leave school at two o’clock every afternoon.', 0]], page=31, h='Are the words in blue actions or things?', ar='الكلمةُ نفسُها: فعلٌ أم اسم؟'),
        ]),
        'f': dict(learn=[
            read('What Is Cleanliness?', ['Cleanliness is about keeping ourselves, our homes, our school, and the community clean.', 'Washing with soap and warm water removes germs and bacteria from your hands. This helps you fight infections like the flu or a bad cold.', 'Dust makes the air dirty and is not healthy for you. Household chores like sweeping the floor can help to keep the air clean.', 'A clean classroom stops bad smells and keeps the air clean. Some studies say a clean classroom can help you study better.', 'When we throw trash in the street, mosquitos and flies sit on it and carry germs in the air.'], page=32, h='Integrated Learning: Natural Science', ar='التعلّمُ المتكامل: النظافة'),
        ], practice=[
            mcq([['Why is washing our hands important?', ['It stops germs.', 'It makes the air dirty.', 'It brings flies.'], 0], ['What does dust do to the air?', ['It makes the air dirty.', 'It keeps the air clean.', 'It stops bad smells.'], 0], ['How can we stop dust?', ['by sweeping the floor', 'by throwing trash in the street', 'by watching TV'], 0], ['What happens when we throw trash in the street?', ['Mosquitos and flies carry germs.', 'The air gets cleaner.', 'Nothing happens.'], 0]], page=32, h='Read and answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['Which sentence uses the Simple Present?', ['When I get on the bus, I listen to music.', 'I’m doing my homework right now.'], 0], ['I feed the cat every day. → Present Progressive:', ['I am feeding the cat.', 'I feeds the cat.'], 0], ['Germs and bacteria love ___ places.', ['dirty', 'clean', 'tidy'], 0]], page=33, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def U3():
    return unit(3, 34, 148, UT[3], CAST, {
        'a': dict(learn=[
            words(V['3a'], page=34, h='Listen, point, and say.', ar='أفعالُ الأنشطة'),
            chant('We’re Having Fun at School', ['We’re having fun at school. Who wants to come along?', 'We’re having fun at school. So come and read this poem!', 'I love to climb a big tree. I prefer to jump rope.', 'I want to score some goals. Football game, here we go!', 'We’re laughing and playing. It’s a special day today.', 'We have balloons and cake. It’s a special day today!'], page=35, h='Read the poem aloud as a class.', ar='اقرأِ القصيدةَ بصوتٍ عالٍ'),
            grammar(['I played football yesterday. · She scored a goal in the game.', 'We carried Abdullah around the football field.', 'I didn’t play football last Thursday.'], page=36, note='الماضي البسيط: -ed / -d، وy ← ied، والنفي did not + المصدر'),
        ], practice=[
            mcq([['I love to ___ a big tree.', ['climb', 'carry'], 0], ['I want to ___ some goals.', ['score', 'shout'], 0], ['We’re ___ and playing. It’s a special day today.', ['laughing', 'crying'], 0]], page=35, h='Read the poem and circle the correct word.', ar='اخترِ الكلمةَ الصحيحة'),
            blank([['She', 'rope during recess. (jump)', 'jumped', ['jumped', 'jumpd', 'jumpied']], ['She', 'a problem in math class. (solve)', 'solved', ['solved', 'solveed', 'solvd']], ['She', 'her book in the playground. (drop)', 'dropped', ['dropped', 'droped', 'dropt']], ['She', 'the teacher’s books to the classroom. (carry)', 'carried', ['carried', 'carryed', 'carred']], ['Hanan didn’t play football. She', 'basketball.', 'played', ['played', 'plaied', 'play']]], page=37, h='Complete the sentences.', ar='أكملْ بالماضي البسيط'),
        ]),
        'b': dict(learn=[
            read('The New Kid', ['The children are playing on the playground. A girl is sitting alone.', '“Who is that?” Izzy asked. “I think she’s a new student,” Julie answered. “Oh, no! She’s crying! Let’s go and say hello.”', '“Hello, I’m Julie.” “Um ... I’m Samantha.”', '“It’s nice to meet you, Samantha. Are you new?” Liz asked. “Yes, my family moved here two weeks ago,” Samantha answered.', '“Why are you sad?” Izzy asked. “I’m alone. I don’t know anyone.” Samantha answered.', '“Don’t cry. Do you want to play with us?” Liz asked. “Yes, please. What are you playing?” Samantha asked.', '“We’re looking for monsters. If you find a monster, you score a point,” Julie answered.', '“That sounds fun.” Samantha joined them. The children laughed and played looking for monsters. They climbed the trees and jumped in the leaves.', 'Samantha picked up some leaves and shouted, “Look! Here’s one!”', 'Liz laughed. “That’s not a monster, Samantha. That’s just a worm.” Samantha dropped the worm. Everyone laughed.'], page=38, h='Listen and read.', ar='استمعْ واقرأ'),
        ], practice=[
            tf([['A girl is sitting alone.', True], ['The girls ask about Samantha.', True], ['Samantha lives with her grandma.', False, 'Her family moved here.'], ['Samantha moved to town two years ago.', False, 'Two weeks ago.'], ['Liz and Julie were nice to Samantha.', True], ['Samantha decided to play with the other children.', True], ['Samantha picked up a real monster.', False, 'It was just a worm.']], page=38, h='Write T (true) or F (false).', ar='صحيحة أم خطأ؟'),
        ]),
        'c': dict(learn=[
            text('<p>القصة: <b>The Country Mouse and the City Mouse</b> — فأرةٌ تعيشُ في الريف، وفأرةٌ تعيشُ في المدينة.</p>', h='Listening and Speaking', ar='الاستماع والتحدّث', page=39),
        ], practice=[
            write(prompt='Tell your partner your favorite story: What is the name of the story? Who is in the story? What happens? What is your favorite part?', ideas=['My favorite story is', 'The characters are', 'My favorite part is when'], page=39, h='Your favorite story', ar='قصّتُك المفضّلة'),
        ]),
        'd': dict(learn=[
            words(V['3d'], page=40, h='Look, read, and match. Listen, point, and say.', ar='مفرداتُ الدرس'),
            grammar(['Did you play with your friends today? Yes, I did.', 'Did you win? No, we didn’t.'], page=41, note='Did + فاعل + المصدر؟ والإجابة Yes, … did. / No, … didn’t.'),
        ], practice=[
            mcq([['My dad needed to ___ my computer. It doesn’t work.', ['fix', 'plant'], 0], ['Mona ___ all her friends to her house.', ['invited', 'needed'], 0], ['Badr ___ the hose for Ahmed. Now he can water the garden again.', ['fixed', 'stopped'], 0], ['They ___ the plants three times yesterday because it’s so dry!', ['watered', 'robbed'], 0], ['I couldn’t find my laptop at home. I think someone ___ us!', ['robbed', 'fixed'], 0], ['We ___ studying for a bit and relaxed in the garden.', ['stopped', 'planted'], 0]], page=40, h='Read and circle the correct words.', ar='اخترِ الكلمةَ الصحيحة'),
            mcq([['“Yes, she did.” — Which question?', ['Did she play with her friends at school?', 'Does she play at school every day?'], 0], ['“No, he didn’t.” — Which question?', ['Did Charlie invite his classmates to his house?', 'Did you invite your classmates to your house?'], 0], ['“Yes, they did.” — Which question?', ['Did Charlie and Tom climb the tree at school?', 'Did Sally climb the tree at school?'], 0], ['“No, I didn’t.” — Which question?', ['Did you play board games at Jack’s house?', 'Do you like to play video games with your friends?'], 0]], page=41, h='Read the answer and check the correct question.', ar='اخترِ السؤالَ المناسب'),
        ]),
        'e': dict(learn=[
            read('Welcome to our great land!', ['Welcome to the Kingdom of Saudi Arabia,', 'The great and blessed land,', 'Where the two Holy Mosques stand.', 'The future will be strong and bright', 'For all the children of the land,', 'The vision will come true', 'And all will be good and right!'], page=42, h='Read the play.', ar='اقرأِ المسرحيّة'),
        ], practice=[
            mcq([['Why were the foreign students very happy?', ['They learned about the plan for the future of the land.', 'They won a game.', 'They went home.'], 0]], page=42, h='Read and answer.', ar='أجِب'),
            blank([['stop →', '', 'stopped', ['stopped', 'stoped', 'stopt']], ['plan →', '', 'planned', ['planned', 'planed', 'plant']], ['clap →', '', 'clapped', ['clapped', 'claped', 'clapt']], ['drop →', '', 'dropped', ['dropped', 'droped', 'dropt']], ['prefer →', '', 'preferred', ['preferred', 'prefered', 'prefert']], ['rob →', '', 'robbed', ['robbed', 'robed', 'robt']]], page=43, h='Say how the words change.', ar='اكتبِ الماضي (مضاعفةُ الحرفِ الأخير)'),
        ]),
        'f': dict(learn=[
            read('Mark Twain', ['Mark Twain was an American writer. He lived a long time ago. He was born in 1835, in Missouri, near the Mississippi River.', 'His dream was to work on a riverboat. When he was older, he worked for a newspaper and on a boat.', 'He was very famous for his funny stories and characters.', 'His most famous books are The Adventures of Tom Sawyer and The Adventures of Huckleberry Finn.', 'Tom was a young boy with a lot of imagination, but he didn’t like to go to school. He loved to climb trees and get into trouble.', 'Huck Finn was a very brave boy. His friends loved and admired him. He was very poor, but this was not a problem for him.'], page=44, h='Integrated Learning: Language Arts', ar='التعلّمُ المتكامل: فنون اللغة'),
        ], practice=[
            mcq([['Who was born in Missouri?', ['Mark Twain', 'Tom Sawyer', 'Huckleberry Finn'], 0], ['Who did his friends admire?', ['Huckleberry Finn', 'Mark Twain', 'Tom Sawyer'], 0], ['Who based his stories on his adventures?', ['Mark Twain', 'Huckleberry Finn', 'Tom Sawyer'], 0], ['Who had a big imagination?', ['Tom Sawyer', 'Huckleberry Finn', 'Mark Twain'], 0]], page=44, h='Write M, T, or H.', ar='مَن هو؟'),
            mcq([['Mark Twain’s books are very …', ['funny', 'sad'], 0], ['We ___ the big tree.', ['climbed', 'carried'], 0], ['What is the past of “laugh”?', ['laughed', 'laught', 'laughd'], 0], ['Samantha is a new student at school.', ['True', 'False'], 0]], page=45, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

STORY4 = ['Peter and Colin went shopping to buy a present for Charlie.', 'First, they went into a bookstore, but they didn’t buy anything there.', 'Colin saw a little cat when they came out of the bookstore.', 'They bought a video game for Charlie in another store.', 'Peter and Colin walked home, but didn’t see the little cat behind them.', 'The little cat followed Peter and Colin home.']

def U4():
    return unit(4, 46, 160, UT[4], CAST, {
        'a': dict(learn=[
            words(V['4a'], page=46, h='Listen, read, and point. Listen, point, and say.', ar='أنشطةُ وقتِ الفراغ'),
            grammar(['Did they play video games last weekend? Yes, they played video games on Saturday.', 'Did you go shopping on Saturday? Yes, I went shopping with my mother.', 'No, I didn’t go shopping on Saturday.'], page=48, note='الأفعالُ المنتظمة (-ed) والشاذّة (go ← went)'),
            chant('A Beautiful Day', ['It was a beautiful day, so we went outside.', 'We wanted to play a game where you have to hide.', 'The game was fun, and we enjoyed the sun.', 'Then it started to get dark. We had to stop the game.', 'We went inside, and watched TV.', 'We saw a great movie, and thought ... home is the place to be!'], page=49, h='Read the poem. Circle the Simple Past forms.', ar='اقرأِ القصيدةَ وحدِّدِ الأفعالَ الماضية'),
        ], practice=[
            ordr(['I didn’t go shopping on Saturday.', 'I slept late on Saturday morning.', 'We planted flowers last weekend.', 'He saw a movie on Saturday night.', 'She took photos at the zoo.'], page=49, h='Order the words to make sentences.', ar='رتِّبِ الكلمات'),
            mcq([['We form the Simple Past by adding ___ at the end of a regular verb that ends in e.', ['-d', '-ed'], 0], ['We ___ the form of an irregular verb in a negative sentence.', ['don’t change', 'change'], 0], ['We ___ the form of an irregular verb in an affirmative sentence.', ['change', 'don’t change'], 0]], page=48, h='Read and choose the correct answer.', ar='اخترِ الصحيح'),
        ]),
        'b': dict(learn=[
            read('Surprise, Surprise!', ['It’s Peter’s older cousin’s high school graduation, so Peter and his cousin Colin went shopping because they wanted to buy him a present.', 'First, they went to the bookstore, but ... “I think Charlie wants a video game,” said Peter. “There’s a new store that sells video games,” said Colin.', 'When they left the bookstore, Colin saw a little cat. “Look, Peter!” He looked around for the cat’s owner. “Come on,” said Peter. “Let’s get Charlie’s present.”', 'They found a video game for Charlie. It was 20 dollars. They bought the video game and left.', 'They decided to walk home. They talked about Charlie’s high school graduation. They didn’t see the little cat behind them.', '“We’re home!” Charlie, Lily, and Sophie came to the door. “You bought Charlie a cat?” asked Sophie.', '“Oh, no! The cat followed us from the shopping mall,” said Colin.', '“We have a surprise for you, Mom!” said all the children at once.'], page=50, h='Listen and read.', ar='استمعْ واقرأ'),
        ], practice=[
            mcq([['Why did Peter and Colin go shopping?', ['to buy a present for Charlie', 'to buy a cat', 'to buy books'], 0], ['What did they buy for Charlie?', ['a video game', 'a book', 'a cat'], 0], ['How much was it?', ['20 dollars', '12 dollars', '30 dollars'], 0], ['What followed them home?', ['a little cat', 'a dog', 'Charlie'], 0]], page=50, h='Read again and answer.', ar='أجِبْ من القصة'),
            order([[[STORY4[i] for i in (3, 0, 5, 2, 1, 4)], ' '.join(STORY4)]], page=50, h='Read again and order the story.', ar='رتِّبْ أحداثَ القصة'),
        ]),
        'c': dict(learn=[
            dialog([['A', 'What after-school activities do you do?'], ['B', 'I play football and I make models.'], ['A', 'Do you do the activity every day?'], ['B', 'No, I play football on Mondays.']], page=51, h='Ask and answer with your partner about your after-school activities.', ar='اسألْ زميلَك عن أنشطتِه بعدَ المدرسة'),
        ], practice=[
            write(prompt='What after-school activity would you like to try?', ideas=['I’d like to try', 'because', 'My favorite activity is'], page=51, h='Write about you.', ar='اكتبْ عن نفسِك'),
        ], auto=False),
        'd': dict(learn=[
            words(V['4d'], page=52, h='Listen and number in order. Listen, point, and say.', ar='الظروفُ (كيف؟)'),
            grammar(['I went there because I had to buy clothes. (reason)', 'I want to ride my bike, but I can’t. (contrast)', 'I go swimming and play tennis on Saturdays. (similar ideas)', 'When I need help with my model city, I can ask you! (time)'], page=53),
        ], practice=[
            mcq([['She can run, ___ she can’t swim.', ['but', 'because'], 0], ['She likes playing the guitar ___ the piano.', ['and', 'but'], 0], ['He got off the bus ___ it stopped.', ['when', 'and'], 0], ['He likes making models, ___ he doesn’t like playing video games.', ['but', 'so'], 0], ['She went outside ___ she wanted to play with the ball.', ['because', 'and'], 0], ['He was tired, ___ he slept a lot.', ['so', 'when'], 0]], page=53, h='Read and circle.', ar='اخترْ أداةَ الربط'),
        ]),
        'e': dict(learn=[], practice=[
            mcq([['The piano player started playing when she was …', ['five years old', 'ten years old', 'two years old'], 0], ['Why is it important to play dominoes carefully?', ['You always think before you make a move.', 'The pieces are small.', 'It is a quiet game.'], 0], ['How does the piano player’s brother play his guitar?', ['loudly', 'quietly', 'badly'], 0]], page=54, h='Read the blog and answer.', ar='اقرأِ المدوّنةَ وأجِب'),
            blank([['quiet →', '', 'quietly', ['quietly', 'quietily']], ['quick →', '', 'quickly', ['quickly', 'quickily']], ['happy →', '', 'happily', ['happily', 'happyly']], ['bad →', '', 'badly', ['badly', 'badily']], ['loud →', '', 'loudly', ['loudly', 'loudily']], ['careful →', '', 'carefully', ['carefully', 'carefuly']], ['slow →', '', 'slowly', ['slowly', 'slowily']], ['lucky →', '', 'luckily', ['luckily', 'luckyly']]], page=55, h='Read and write the adverbs.', ar='كوِّنِ الظرف: +ly أو +ily'),
            blank([['He wants to win the race, so he’s running', '.', 'quickly', ['quickly', 'slowly', 'loudly']], ['My little brother is sleeping, so we have to talk', '.', 'quietly', ['quietly', 'loudly', 'badly']], ['She isn’t good at playing the piano. She plays', '.', 'badly', ['badly', 'happily', 'luckily']], ['Put the model plane down', '. You don’t want to drop it.', 'carefully', ['carefully', 'quickly', 'loudly']]], page=55, h='Complete with the correct adverb.', ar='أكملْ بالظرفِ المناسب'),
        ]),
        'f': dict(learn=[
            read('Games from the Past', ['These are all games that people played in the past, but they are still popular today.', 'Hopscotch: Nine numbered squares are drawn in chalk on the ground outside. Players throw a small marker onto a square and then hop carefully on one foot on each open square.', 'Blind Man’s Bluff: It’s like tag and is played outside. One player is blindfolded and tries to catch one of the other players. The other players run away quickly.', 'Dodgeball: It’s played with lots of people. One person has the ball. They throw the ball and try to hit someone else in the game.'], page=56, h='Integrated Learning: Social Studies', ar='التعلّمُ المتكامل: ألعابٌ من الماضي'),
        ], practice=[
            mcq([['How do players mark a square in hopscotch?', ['They throw a small marker onto a square.', 'They draw a circle.', 'They kick a ball.'], 0], ['How do players move in hopscotch?', ['They hop on one foot.', 'They run quickly.', 'They walk slowly.'], 0], ['How is blind man’s bluff like tag?', ['One player tries to catch the other players.', 'It is played with a ball.', 'It is played inside.'], 0], ['Hopscotch is a game played with a blindfold.', ['False', 'True'], 0]], page=56, h='Read and answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['The opposite of inside is …', ['outside', 'upside', 'beside'], 0], ['The opposite of loudly is …', ['quietly', 'quickly'], 0], ['What word do you use when you record yourself and upload the video to the internet?', ['vlogging', 'texting', 'hiding'], 0], ['I wanted to ride my bike, ___ it started to rain.', ['but', 'because'], 0]], page=57, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def VOCAB():
    return [lesson('vocab', 'Vocabulary — Part 1', 'مفرداتُ الفصلِ الأوّل', (112, 113), badge='📚', cast=CAST, learn=[
        text('<p>مفرداتُ الوحداتِ من فهرسِ الكتاب (Vocabulary ص ١١٢–١١٣): اضغطْ أيَّ كلمةٍ لتسمعَ نطقَها.</p>', h='Vocabulary', ar='المفردات', page=112),
        words(V['W'] + V['Wn'], page=6, h='Welcome!', ar='أهلًا بعودتك'),
        words(V['1a'] + V['1d'], page=10, h='Unit 1 · Family Events', ar='الوحدة الأولى'),
        words(V['2a'] + V['2d'], page=22, h='Unit 2 · Chores', ar='الوحدة الثانية'),
        words(V['3a'] + V['3d'], page=34, h='Unit 3 · Stories', ar='الوحدة الثالثة'),
        words(V['4a'] + V['4d'], page=46, h='Unit 4 · After-School Fun', ar='الوحدة الرابعة'),
    ], auto=False)]

UNITS = [
    dict(n=0, t='Welcome!', ar='أهلًا بعودتك', c='#e0592a', p=[4, 9], items=U0()),
    dict(n=1, t='Family Events', ar='مناسباتٌ عائليّة', c='#1f7ae0', p=[10, 21], items=U1()),
    dict(n=2, t='Chores', ar='الأعمالُ المنزليّة', c='#2f8f4a', p=[22, 33], items=U2()),
    dict(n=3, t='Stories', ar='القصص', c='#8a3ab8', p=[34, 45], items=U3()),
    dict(n=4, t='After-School Fun', ar='متعةُ ما بعدَ المدرسة', c='#c8102e', p=[46, 57], items=U4()),
    dict(n=0, t='Vocabulary', ar='المفردات', c='#0f8b8d', p=[112, 113], items=VOCAB()),
]
TOC_EXTRA = [
    {'t': 'Workbook — كتاب التمارين', 'items': [['Workbook (الغلاف)', 117], ['Welcome!', 120], ['Unit 1: Family Events', 124], ['Unit 2: Chores', 136], ['Unit 3: Stories', 148], ['Unit 4: After-School Fun', 160]]},
]
