"""We Can! Student's Book 3 — Part 1 (الصف الثالث الابتدائي – الفصل الدراسي الأول).
النصوص الإنجليزية منقولة من صفحات الكتاب. أرقام الصفحات المطبوعة (صفحة PDF = المطبوعة + 6)."""
from dsl import *

META = dict(
    title='We Can! 3 – الإنجليزي – الصف الثالث – الفصل الأول', short='We Can! 3',
    sub='الصفّ الثالث الابتدائيّ · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='الصفّ الثالث الابتدائيّ · الفصل الأوّل',
    label='إنجليزي الثالث', name='We Can! 3', badge='3', off=6, abcId='abc',
    intro='حواراتٌ بأصواتِ شخصيّاتِها، وقواعدُ في سياق، وأناشيدُ ونصوصٌ للقراءة، وأصواتُ المقاطع — استمعْ وتدرّبْ والعبْ. كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['whale', 'tennis', 'wash the dishes', 'pilot', 'yesterday', 'falcon'], creditTop=69, creditColor='#2f8f4a')

CAST = {
    'T': ['Teacher', '#2a6f97', 'T', '👨‍🏫'], 'F': ['Teacher', '#b0407a', 'F', '👩‍🏫'],
    'Jack': ['Jack', '#1a74b8', 'b1', '👦'], 'Hashim': ['Hashim', '#c0571a', 'b2', '👦'], 'Kim': ['Kim', '#7a4ad8', 'b3', '👦'],
    'B1': ['Boy', '#1a74b8', 'b1', '👦'], 'B2': ['Boy', '#7a4ad8', 'b2', '👦'], 'B3': ['Boy', '#c0571a', 'b3', '🧒'],
    'G1': ['Girl', '#e07a1a', 'g1', '👧'], 'G2': ['Girl', '#e0592a', 'g2', '👧'], 'G3': ['Girl', '#2a9d8f', 'g3', '👧'],
    'A': ['Person A', '#1a74b8', 'b1', '🙋‍♂️'], 'B': ['Person B', '#c03a8a', 'g1', '🙋‍♀️'],
}
WB = lambda goal: 70 + goal

def U1():
    ut = "Unit 1 · It's Nice to Meet You!"
    return [
        lesson('u1a', 'Finding Out Time', 'لنتعرّف', (2, 3), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(1), WB(2)), learn=[
            dialog([['Jack', "Hi. I'm Jack. What's your name?"], ['Hashim', "My name's Hashim."], ['Jack', 'How old are you?'], ['Hashim', "I'm eleven years old."], ['Jack', 'Where do you live?'], ['Hashim', 'I live in Jeddah.'], ['Jack', 'Nice to meet you.'], ['Hashim', 'Nice to meet you, too.']], page=2, h='Listen and practice.', ar='استمعْ وتدرّب'),
            dialog([['B1', "What's your name?"], ['B2', "My name's Hashim."], ['B1', 'How old are you?'], ['B2', "I'm eleven years old."], ['B1', 'Where do you live?'], ['B2', 'I live in Jeddah.']], page=2, h='Small Talk: Ask your partner and get the real answers.', ar='اسألْ زميلَك واحصلْ على إجاباتٍ حقيقيّة'),
            words([['Madinah', '🕌', 'المدينة المنورة'], ['Abha', '⛰️', 'أبها'], ['Dammam', '🏙️', 'الدمام'], ['Riyadh', '🌆', 'الرياض'], ['Jizan', '🏰', 'جازان'], ['Jeddah', '🌊', 'جدة']], page=3, h='Where do you live? Listen, match, and circle the correct age.', ar='أين تسكن؟'),
            grammar(['to be: He / She is ... / Is he / she …', 'They are … / Are they …'], page=3),
        ], practice=[
            mcq([['Where do you live?', ['I live in Jeddah.', "I'm eleven years old.", "My name's Hashim."], 0], ['How old are you?', ["I'm eleven years old.", 'I live in Riyadh.', 'Nice to meet you.'], 0], ["What's your name?", ["My name's Hashim.", 'I live in Abha.', "I'm fine."], 0]], h='Choose the answer.', ar='اخترِ الإجابة'),
            write(prompt="What's your name? How old are you? Where do you live?", ideas=["My name's", "I'm", 'years old.', 'I live in'], model="My name's Hashim. I'm eleven years old. I live in Jeddah.", page=2, h='Small Talk: write your real answers.', ar='اكتبْ إجاباتِك'),
            check([['act out the talks about meeting someone with a partner.', 'أمثّلُ محادثةَ التعارف'], ['ask and answer questions about name, age, and where someone lives.', 'أسألُ وأجيبُ عن الاسمِ والعمرِ والسكن']], page=3),
        ]),
        lesson('u1b', 'Grammar in Action', 'القواعد في سياق', (4, 5), unit_t=ut, badge='🧩', cast=CAST, wbp=(WB(3), WB(4)), learn=[
            read('', ["Hello. My name is Kim. I'm eleven years old and I live in New York.", 'This is my mother. Her name is Jasmine.', 'These are my sisters. Their names are Judy and Rose.', 'This is our little brother. His name is Pete.'], page=4, h='Listen, point, and repeat. Then number.', ar='استمعْ وأشِرْ وردِّد', v='b3'),
            chant('', ['My name is Kim.', 'Your name is …', 'His name is …', 'Her name is …', 'Our names are …', 'Your names are …', 'Their names are …'], page=4, h='Listen, point, and say. Then write.', ar='استمعْ وأشِرْ وقُل'),
            dialog([['A', 'Whose shoes are these?'], ['B', "They're Steve's."], ['G1', "They're his."]], page=5, h='Whose … are these? Whose clothes are these? Listen and match.', ar='لِمَن هذه؟'),
            grammar(['Whose … is it / are they?', "… mine / yours / his / hers / ours / theirs / Steve's …"], page=5),
        ], practice=[
            mcq([['This is my mother. ___ name is Jasmine.', ['Her', 'His', 'Their'], 0], ['This is our little brother. ___ name is Pete.', ['His', 'Her', 'Our'], 0], ['These are my sisters. ___ names are Judy and Rose.', ['Their', 'His', 'Her'], 0], ['Whose shoes are these? They\'re ___.', ['his', 'he', 'him'], 0]], h='Choose.', ar='اختر'),
            check([['talk about people and things using my, your, his …', 'أتحدّثُ مستخدمًا ضمائرَ الملكيّة'], ["ask using \"Whose...?\" and answer using mine, yours, his, hers, ours, theirs, or (name)'s.", 'أسألُ بـ Whose وأجيب']], page=5),
        ]),
        lesson('u1c', 'Rhythms and Reading', 'الأناشيد والقراءة', (6, 7), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(5), WB(6)), learn=[
            chant('I have a …', ['I have a b,', 'You have an i,', 'He has a c,', 'She has a y,', 'If you have a c, an l, an e,', 'Then we have all the letters', 'To write bicycle.', '', 'I have a c,', 'You have an o,', 'He has an m,', 'She has a p,', 'If you have u-t-e-r,', 'Then we have all the letters', 'To write computer.'], page=6, h='Listen, chant, and point. Point and read by yourself.', ar='استمعْ وأنشِدْ واقرأ'),
            grammar(['have … / has …', 'can … / can\'t …'], page=6),
            dialog([['B1', 'I have a d, an e, and an s. What about you?'], ['B2', 'I have an r and an s. We can write dress.'], ['B1', 'Can we write hat?'], ['B2', "No, we can't write hat."]], page=7, h='Letter Sharing Game: Can you write words with your partner?', ar='لعبةُ مشاركةِ الحروف'),
        ], practice=[
            spell([['bicycle', '🚲'], ['computer', '💻'], ['dress', '👗']], h='Spell the words.', ar='رتِّبِ الحروفَ لتكتبَ الكلمة'),
            mcq([['I ___ a b.', ['have', 'has'], 0], ['He ___ a c.', ['has', 'have'], 0], ['She ___ a y.', ['has', 'have'], 0], ['You ___ an i.', ['have', 'has'], 0]], h='have or has?', ar='have أم has؟'),
            check([['chant the I have, You have ... chant.', 'أنشدُ الأنشودة'], ["choose letters and say which words I can or can't write.", 'أختارُ حروفًا وأقولُ ما أستطيعُ كتابتَه']], page=7),
        ]),
        lesson('u1d', 'Phonics: ee, ea, i_e, ie, ai, ay', 'الأصوات', (8, 9), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(7), WB(8)), learn=[
            abc([['ee', 'meet', '🤝', '/ee/'], ['ea', 'meat', '🥩', '/ea/'], ['i_e', 'rice', '🍚', '/i_e/'], ['ie', 'pie', '🥧', '/ie/'], ['ai', 'rain', '🌧️', '/ai/'], ['ay', 'play', '⚽', '/ay/']], page=8, h='Listen, point, and practice.', ar='استمعْ إلى صوتِ كلِّ مقطع'),
            words([['meat', '🥩', 'لحم'], ['read', '📖', 'يقرأ'], ['meet', '🤝', 'يقابل'], ['cheese', '🧀', 'جبن'], ['rice', '🍚', 'أرز'], ['pine', '🌲', 'صنوبر'], ['pie', '🥧', 'فطيرة'], ['tie', '👔', 'ربطة عنق'], ['rain', '🌧️', 'مطر'], ['train', '🚆', 'قطار'], ['play', '⚽', 'يلعب'], ['day', '☀️', 'يوم'], ['August', '📅', 'أغسطس']], page=8, h='Listen, say, and match.', ar='استمعْ وقُل'),
            advice("Show me your friend and I'll tell you who you are.", 'أرِني صديقَك أقلْ لك مَن أنت', page=8),
        ], practice=[
            blank([['s', 'l', 'ea', ['ea', 'ee'], '🦭', 'seal'], ['sl', 'p', 'ee', ['ee', 'ea'], '😴', 'sleep'], ['sh', 'p', 'ee', ['ee', 'ea'], '🐑', 'sheep'], ['p', 'ch', 'ea', ['ea', 'ee'], '🍑', 'peach']], page=8, h='Write the words. Use ea or ee.', ar='اكتبْ ea أو ee'),
            check([['read and write words with ee, ea; meet, meat, i_e, ie; rice, tie and ai, ay; train, play.', 'أقرأُ وأكتبُ كلماتٍ بهذه المقاطع'], ['listen, choose answers, and ask my partner.', 'أستمعُ وأختارُ وأسألُ زميلي']], page=9),
        ]),
    ]

def U2():
    ut = 'Unit 2 · Sea Animals'
    return [
        lesson('u2a', 'Finding Out Time', 'لنتعرّف', (10, 11), unit_t=ut, badge='🐳', cast=CAST, wbp=(WB(9), WB(10)), learn=[
            words([['a whale', '🐋', 'حوت'], ['a seahorse', '🦄', 'فرس البحر'], ['dolphins', '🐬', 'دلافين'], ['a walrus', '🦭', 'فظ'], ['sharks', '🦈', 'أسماك قرش'], ['seals', '🦭', 'فقمات']], page=10, h='Listen, point, and practice.', ar='استمعْ وأشِرْ وتدرّب'),
            words([['big', '🐘', 'كبير'], ['slow', '🐌', 'بطيء'], ['fast', '⚡', 'سريع'], ['fat', '🐷', 'سمين'], ['scary', '😱', 'مخيف'], ['cute', '🥰', 'لطيف']], page=10, h='a whale / big · a seahorse / slow · dolphins / fast · a walrus / fat · sharks / scary · seals / cute', ar='صفاتُ الحيواناتِ البحريّة'),
            dialog([['G1', "What's that?"], ['G2', "It's a whale."], ['G1', 'What do you think about it?'], ['G2', "I think it's big."], ['G1', 'What are those?'], ['G2', "They're sharks."], ['G1', 'What do you think about them?'], ['G2', "I don't think they're cute."]], page=10, h='Small Talk: Ask your partner and get the real answers.', ar='اسألْ زميلَك'),
            chant('My Opinion', ['I think a seahorse is cute.', 'I think sharks are scary.', "I don't think whales are fast."], page=11, h='Example sentences', ar='أمثلة'),
        ], practice=[
            match(['a whale', 'a seahorse', 'dolphins', 'a walrus', 'sharks', 'seals'], ['big', 'slow', 'fast', 'fat', 'scary', 'cute'], page=10, h='Match the animal and the word.', ar='صِلِ الحيوانَ بصفتِه'),
            check([['ask and answer four questions about sea animals.', 'أسألُ وأجيبُ عن الحيواناتِ البحريّة'], ['say what I think about two sea animals.', 'أعبّرُ عن رأيي في حيوانين بحريّين']], page=11),
        ]),
        lesson('u2b', 'Grammar in Action', 'القواعد في سياق', (12, 13), unit_t=ut, badge='🧩', cast=CAST, wbp=(WB(11), WB(12)), learn=[
            words([['cute', '🥰', 'لطيف'], ['cuter', '🥰', 'ألطف'], ['the cutest', '🥰', 'الألطف'], ['scary', '😱', 'مخيف'], ['scarier', '😱', 'أكثر إخافة'], ['the scariest', '😱', 'الأكثر إخافة'], ['fast', '⚡', 'سريع'], ['faster', '⚡', 'أسرع'], ['the fastest', '⚡', 'الأسرع'], ['big', '🐘', 'كبير'], ['bigger', '🐘', 'أكبر'], ['the biggest', '🐘', 'الأكبر']], page=12, h='Listen, point, and say.', ar='صيغُ المقارنةِ والتفضيل'),
            chant('Sea Animals', ['I think … a dolphin is cute.', 'A seahorse is cuter than a dolphin.', 'A baby seal is the cutest.', 'I think … whales are fast.', 'Sharks are faster than whales.', 'Dolphins are the fastest.'], page=12, h='Listen, point, and chant Sea Animals.', ar='استمعْ وأنشِد'),
            words([['octopus', '🐙', 'أخطبوط'], ['jellyfish', '🪼', 'قنديل البحر'], ['squid', '🦑', 'حبّار'], ['shark', '🦈', 'قرش'], ['crab', '🦀', 'سرطان البحر'], ['starfish', '⭐', 'نجم البحر']], page=13, h='Three Hints Game: Can you listen to three hints and guess which sea animal it is?', ar='لعبةُ التلميحاتِ الثلاثة'),
        ], practice=[
            mcq([['A seahorse is ___ than a dolphin.', ['cuter', 'cute', 'the cutest'], 0], ['Sharks are ___ than whales.', ['faster', 'fast', 'the fastest'], 0], ['Dolphins are the ___.', ['fastest', 'faster', 'fast'], 0], ['A whale is ___ than a seal.', ['bigger', 'biger', 'the biggest'], 0]], h='Choose.', ar='اخترِ الصيغةَ الصحيحة'),
            check([['chant the Sea Animals chant.', 'أنشدُ الأنشودة'], ['say two things I think about two sea animals.', 'أعبّرُ عن رأيي في حيوانين بحريّين']], page=13),
        ]),
        lesson('u2c', 'Rhythms and Reading', 'الأناشيد والقراءة', (14, 15), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(13), WB(14)), learn=[
            chant('Just Like Something', ['As slippery as an eel.', 'As fat as a walrus.', 'As big as a whale.', 'As fast as a dolphin.', 'As scary as a shark.', 'As cute as a baby seal.', 'As slow as a seahorse.', 'As noisy as a seagull.'], page=14, h='Listen, chant, and do. Then practice in pairs.', ar='استمعْ وأنشِدْ ومثِّل'),
            read('Reading Race', ['It is as white as snow and as strong as a lion.', 'It is as scary as a tiger and as quiet as a fish.', "It's beautiful and as fast as the wind.", 'It is very quiet and as slow as a snail.', 'It is smaller than a cat and as gray as an elephant.'], page=15, h='Reading Race: Can you read fast and match sentences and animals?', ar='سباقُ القراءة'),
        ], practice=[
            mcq([['As fat as a ___.', ['walrus', 'dolphin', 'seahorse'], 0], ['As fast as a ___.', ['dolphin', 'walrus', 'whale'], 0], ['As slow as a ___.', ['seahorse', 'shark', 'dolphin'], 0], ['As noisy as a ___.', ['seagull', 'seal', 'eel'], 0]], h='Complete the chant.', ar='أكملْ من الأنشودة'),
            check([['act out the Just Like Something chant with a partner.', 'أمثّلُ الأنشودةَ مع زميلي'], ['read and match sentences and animals by myself.', 'أقرأُ وأطابقُ الجملَ بالحيوانات']], page=15),
        ]),
        lesson('u2d', 'Phonics: oa, ow, ou', 'الأصوات', (16, 17), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(15), WB(16)), learn=[
            abc([['oa', 'goat', '🐐', '/oa/'], ['ow', 'snow', '❄️', '/ow/'], ['ou', 'house', '🏠', '/ou/'], ['ow', 'cow', '🐄', '/ow2/']], page=16, h='Listen and practice.', ar='استمعْ إلى صوتِ كلِّ مقطع'),
            words([['goat', '🐐', 'ماعز'], ['snow', '❄️', 'ثلج'], ['boat', '⛵', 'قارب'], ['window', '🪟', 'نافذة'], ['yellow', '🟨', 'أصفر'], ['coat', '🧥', 'معطف'], ['house', '🏠', 'بيت'], ['mouse', '🐭', 'فأر'], ['cow', '🐄', 'بقرة'], ['brown', '🟫', 'بني'], ['clown', '🤡', 'مهرّج'], ['how', '❓', 'كيف'], ['now', '⏱️', 'الآن']], page=16, h='Listen, say, and match.', ar='استمعْ وقُل'),
            advice('The patient fisherman catches the best fish.', 'الصيّادُ الصبورُ يصطادُ أفضلَ سمكة', page=16),
            read("This is Jack's House", ["This is Jack's house.", "This is the cheese that is in Jack's house.", "This is the mouse that eats the cheese that is in Jack's house.", "This is the cat that chases the mouse that eats the cheese that is in Jack's house.", "This is the snake that scares the cat that chases the mouse that eats the cheese that is in Jack's house.", "This is the cow with the pointed horns that tosses the snake that scares the cat that chases the mouse that eats the cheese that is in Jack's house."], page=17, h='Read and complete. Now read and say as fast as you can!', ar='اقرأْ وأكمل'),
        ], practice=[
            blank([['This is the cheese that is in Jack\'s', '.', 'house', None], ['This is the', 'that eats the cheese.', 'mouse', None], ['This is the', 'that chases the mouse.', 'cat', None], ['This is the', 'that scares the cat.', 'snake', None], ['This is the', 'with the pointed horns.', 'cow', None]], bank=['snake', 'cat', 'house', 'cow', 'mouse'], page=17, h='Read and complete.', ar='أكملْ من الكلماتِ في الصندوق'),
            sort(['oa / ow (goat, snow)', 'ou / ow (house, cow)'], [['boat', 0], ['coat', 0], ['window', 0], ['yellow', 0], ['mouse', 1], ['brown', 1], ['clown', 1], ['now', 1]], page=16, h='Sort the words by sound.', ar='صنِّفْ حسبَ الصوت'),
            check([['read and write words with oa, ow; goat, snow, ou, ow; house, cow.', 'أقرأُ وأكتبُ كلماتٍ بهذه المقاطع'], ['read and complete a rhyme by myself.', 'أقرأُ وأكملُ أنشودة']], page=17),
        ]),
    ]

def U3():
    ut = 'Unit 3 · Sports and Activities'
    return [
        lesson('u3a', 'Finding Out Time', 'لنتعرّف', (18, 19), unit_t=ut, badge='🎾', cast=CAST, wbp=(WB(17), WB(18)), learn=[
            words([['tennis', '🎾', 'تنس'], ['football', '⚽', 'كرة القدم'], ['basketball', '🏀', 'كرة السلة'], ['horse riding', '🏇', 'ركوب الخيل'], ['volleyball', '🏐', 'الكرة الطائرة']], page=18, h='Common Sports — Listen, point, and practice.', ar='رياضاتٌ شائعة'),
            words([['scuba diving', '🤿', 'الغوص'], ['sky diving', '🪂', 'القفز المظلّي'], ['hang gliding', '🪁', 'الطيران الشراعي'], ['bungee jumping', '🪢', 'القفز بالحبل'], ['rock climbing', '🧗', 'تسلّق الصخور']], page=18, h='Dangerous Sports', ar='رياضاتٌ خطِرة'),
            dialog([['B1', 'What sport or activity do you like?'], ['B2', 'I like tennis.'], ['B1', 'What sport or activity do you want to try?'], ['B2', 'I want to try scuba diving.'], ['B1', 'What sport does your brother like?'], ['B2', 'He likes football.'], ['B1', 'What sport does he want to try?'], ['B2', 'He wants to try rock climbing.']], page=18, h='Small Talk: Ask your partner and get the real answers.', ar='اسألْ زميلَك'),
        ], practice=[
            sort(['Common Sports', 'Dangerous Sports'], [['tennis', 0], ['football', 0], ['basketball', 0], ['volleyball', 0], ['horse riding', 0], ['scuba diving', 1], ['sky diving', 1], ['hang gliding', 1], ['bungee jumping', 1], ['rock climbing', 1]], page=18, h='Sort the sports.', ar='صنِّفِ الرياضات'),
            check([['ask and answer two questions about sports and activities.', 'أسألُ وأجيبُ عن الرياضات'], ['remember what sports and activities two of my friends like or want to try.', 'أتذكّرُ ما يحبُّه زميلاي من رياضات']], page=19),
        ]),
        lesson('u3b', 'Grammar in Action', 'القواعد في سياق', (20, 21), unit_t=ut, badge='🧩', cast=CAST, wbp=(WB(19), WB(20)), learn=[
            chant('Verb Helpers', ["Do you … ? Yes, I do. No, I don't.", "Does he … ? Yes, he does. No, he doesn't.", "Does she … ? Yes, she does. No, she doesn't.", "Do we … ? Yes, you do. No, you don't.", "Do they … ? Yes, they do. No, they don't."], page=20, h='Listen and practice.', ar='استمعْ وتدرّب'),
            words([['play tennis', '🎾', 'يلعب التنس'], ['play volleyball', '🏐', 'يلعب الكرة الطائرة'], ['play basketball', '🏀', 'يلعب كرة السلة'], ['play football', '⚽', 'يلعب كرة القدم'], ['play golf', '⛳', 'يلعب الغولف'], ['ski', '⛷️', 'يتزلّج'], ['snowboard', '🏂', 'التزلّج على اللوح'], ['ride a horse', '🏇', 'يركب حصانًا'], ['jog', '🏃', 'يهرول'], ['do pottery', '🏺', 'صناعة الفخار'], ['do painting', '🎨', 'الرسم'], ['play computer games', '🎮', 'ألعاب الحاسوب'], ['play word games', '🔠', 'ألعاب الكلمات']], page=20, h='Listen, say, and do. Ball Sports: Play … · Individual Sports · Other Activities: Do … / Play …', ar='استمعْ وقُلْ ومثِّل'),
            dialog([['B1', 'Do you play computer games?'], ['B2', 'Yes, I do.'], ['B1', 'Does your father play golf?'], ['B2', "No, he doesn't."], ['B1', 'Does your brother do karate?'], ['B2', 'Yes, he does.']], page=21, h='Question and Answer Race: Can you ask six questions in one minute?', ar='سباقُ الأسئلة'),
        ], practice=[
            mcq([['Do you play tennis?', ['Yes, I do.', 'Yes, he does.', 'Yes, she does.'], 0], ['Does he play golf?', ["No, he doesn't.", "No, I don't.", "No, they don't."], 0], ['Does she ski?', ['Yes, she does.', 'Yes, I do.', 'Yes, they do.'], 0], ['Do they jog?', ["No, they don't.", "No, he doesn't.", "No, she doesn't."], 0]], h='Choose the answer.', ar='اخترِ الإجابة'),
            check([['chant the Verb Helpers chant.', 'أنشدُ الأنشودة'], ['ask six questions about sports and activities.', 'أسألُ ستّةَ أسئلةٍ عن الرياضات']], page=21),
        ]),
        lesson('u3c', 'Rhythms and Reading', 'الأناشيد والقراءة', (22, 23), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(21), WB(22)), learn=[
            words([['exciting', '🤩', 'مثير'], ['more exciting', '🤩', 'أكثر إثارة'], ['the most exciting', '🤩', 'الأكثر إثارة'], ['boring', '🥱', 'ممل'], ['more boring', '🥱', 'أكثر مللًا'], ['the most boring', '🥱', 'الأكثر مللًا'], ['dangerous', '⚠️', 'خطِر'], ['more dangerous', '⚠️', 'أكثر خطورة'], ['the most dangerous', '⚠️', 'الأكثر خطورة'], ['difficult', '🧩', 'صعب'], ['more difficult', '🧩', 'أصعب'], ['the most difficult', '🧩', 'الأصعب']], page=22, h='Listen, point, and say.', ar='استمعْ وأشِرْ وقُل'),
            chant('More and Most', ['Horse riding is more exciting than cycling.', 'Is it?', 'Rock climbing is more dangerous than jogging.', 'Really?', 'Roller skating is more exciting than running.', 'Is it?', 'Hang gliding is the most dangerous.', "What's the most exciting for you?"], page=22, h='Listen, point, and chant More and Most.', ar='استمعْ وأنشِد'),
            read('The Traditional Sport of Falconry', ['Falconry is a popular sport in the Kingdom of Saudi Arabia.', 'Many people have falcons that are trained to hunt other birds and animals.', 'Falcons are very strong birds. They can fly fast and dive even faster.', 'They see very far, so they can spot animals that are kilometers away.', 'They have very sharp talons that they use to attack and catch their prey.', 'They are amazing to watch!'], page=23),
        ], practice=[
            tf([['Many people in Saudi Arabia like falconry.', True], ['Falcons slow down when they dive to catch an animal.', False], ['Falcons can see very far.', True], ['Falcons have soft talons.', False]], page=23, h='Read and say if the sentences are True or False.', ar='اقرأْ: صحيحة أم خطأ؟'),
            check([['read and write a new More and Most chant by myself.', 'أقرأُ وأكتبُ أنشودةً جديدة'], ['read and talk about a traditional sport.', 'أقرأُ وأتحدّثُ عن رياضةٍ تقليديّة']], page=23),
        ]),
        lesson('u3d', 'Phonics: oi, oy, ere, ear, air', 'الأصوات', (24, 25), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(23), WB(24)), learn=[
            abc([['oy', 'toy', '🧸', '/oy/'], ['oi', 'coin', '🪙', '/oi/'], ['ere', 'where', '❓', '/ere/'], ['air', 'hair', '💇', '/air/'], ['ear', 'bear', '🐻', '/ear/']], page=24, h='Listen, say, and match.', ar='استمعْ إلى صوتِ كلِّ مقطع'),
            words([['toy', '🧸', 'لعبة'], ['coin', '🪙', 'عملة معدنية'], ['boy', '👦', 'ولد'], ['point', '👉', 'يشير'], ['where', '❓', 'أين'], ['hair', '💇', 'شعر'], ['bear', '🐻', 'دب']], page=24, h='Listen, say, and match.', ar='استمعْ وقُل'),
            advice('A healthy mind needs a healthy body.', 'العقلُ السليمُ في الجسمِ السليم', page=24),
            chant("I'd like to … but", ["I'd like to play tennis but I have no racket.", "I'd like to try falconing but I have no falcon.", "I'd like to try riding but I have no horse.", "I'd like to try scuba diving but there is no sea.", "I'd like to try rock climbing but there is no rock.", "I'd like to try sky diving but there is no plane.", "I'd like to try cooking but don't know how.", "I'd like to try painting but don't know how.", 'Try photography!', "I have no camera and don't know how!"], page=25, h='Listen and match the parts. Then chant.', ar='استمعْ وصِلِ الأجزاءَ ثم أنشِد'),
        ], practice=[
            blank([['I want to eat a p', '.', 'ear', ['ear', 'air', 'ere'], '🍐', 'I want to eat a pear.'], ['Look at this p', 'of shoes.', 'air', ['air', 'ear', 'ere'], '👟', 'Look at this pair of shoes.'], ["I'd like to sit on that ch", '.', 'air', ['air', 'ear', 'ere'], '🪑', "I'd like to sit on that chair."], ["He's w", 'ing a blue coat.', 'ear', ['ear', 'air', 'ere'], '🧥', "He's wearing a blue coat."]], page=24, h='Write ere, ear, or air.', ar='اكتبْ ere أو ear أو air'),
            match(["I'd like to play tennis", "I'd like to try riding", "I'd like to try scuba diving", "I'd like to try sky diving"], ['but I have no racket.', 'but I have no horse.', 'but there is no sea.', 'but there is no plane.'], page=25, h='Listen and match the parts.', ar='صِلِ الأجزاء'),
            check([['read and write words with oi, oy; coin, boy, ere, ear, air; where, bear, hair.', 'أقرأُ وأكتبُ كلماتٍ بهذه المقاطع'], ["match and chant the I'd like to … but chant.", 'أصلُ وأنشد']], page=25),
        ]),
    ]

def U4():
    ut = 'Unit 4 · Chores'
    CH = [['feed the fish', '🐟', 'يطعم السمك'], ['set the table', '🍽️', 'يجهّز المائدة'], ['wash the dishes', '🧽', 'يغسل الصحون'], ['vacuum the floor', '🧹', 'يكنس الأرض بالمكنسة'],
          ['clean up your room', '🛏️', 'ينظّف غرفته'], ['go shopping', '🛒', 'يتسوّق'], ['take out the trash', '🗑️', 'يُخرج القمامة'], ['fold the laundry', '👕', 'يطوي الغسيل']]
    return [
        lesson('u4a', 'Finding Out Time', 'لنتعرّف', (26, 27), unit_t=ut, badge='🧹', cast=CAST, wbp=(WB(25), WB(26)), learn=[
            words(CH, page=26, h='Listen, say, and do.', ar='استمعْ وقُلْ ومثِّل'),
            dialog([['G1', 'What chores do you do?'], ['G2', 'I feed the fish.'], ['G1', 'Do you take out the trash, too?'], ['G2', 'Yes, I do sometimes.'], ['G1', 'What chores does your sister do?'], ['G2', 'She sets the table.'], ['G1', 'Does she vacuum the floor?'], ['G2', 'Yes, she does sometimes.']], page=26, h='Small Talk: Ask your partner and get the real answers.', ar='اسألْ زميلَك'),
            text('<p class="en" dir="ltr">Always (2 points) · Sometimes (1 point) · Never (0 points)<br>13 or more: I\'m a great helper at home.<br>9–12: I\'m a good helper at home.<br>5–8: I\'m an average helper at home.<br>0–4: I\'m a poor helper at home.</p>', h='Check Your Chores: Can you check your answers and find out your score?', ar='احسبْ نقاطَك', page=27),
        ], practice=[
            write(prompt='What kind of helper are you at home?', ideas=["I'm a great helper at home.", "I'm a good helper at home.", 'I feed the fish.', 'I set the table.'], page=27, h='Write.', ar='اكتبْ أيَّ نوعٍ من المساعدين أنت'),
            check([['ask a partner two questions about his or her chores.', 'أسألُ زميلي عن أعمالِه المنزليّة'], ['say what kind of helper I am at home.', 'أقولُ أيَّ مساعدٍ أنا في البيت']], page=27),
        ]),
        lesson('u4b', 'Grammar in Action', 'القواعد في سياق', (28, 29), unit_t=ut, badge='🧩', cast=CAST, wbp=(WB(27), WB(28)), learn=[
            dialog([['A', 'feed'], ['B', 'feeds'], ['A', 'set'], ['B', 'sets'], ['A', 'wash'], ['B', 'washes'], ['A', 'vacuum'], ['B', 'vacuums'], ['A', 'clean'], ['B', 'cleans'], ['A', 'go'], ['B', 'goes'], ['A', 'take'], ['B', 'takes'], ['A', 'fold'], ['B', 'folds']], page=28, h='Listen and practice saying the words in pairs.', ar='تدرّبوا على الكلماتِ في أزواج'),
            chant('Chores', ['I wash the dishes.', 'You wash the dishes.', 'He washes the dishes.', 'She washes the dishes.', 'We wash the dishes.', 'You wash the dishes.', 'They wash the dishes.'], page=28, h='Listen and chant Chores.', ar='استمعْ وأنشِد'),
        ], practice=[
            mcq([['He ___ the table.', ['sets', 'set'], 0], ['I ___ the fish.', ['feed', 'feeds'], 0], ['She ___ the dishes.', ['washes', 'wash'], 0], ['They ___ the dishes.', ['wash', 'washes'], 0]], page=29, h='Make Sentences: choose the right verb.', ar='كوِّنْ جملًا صحيحة'),
            order([[['He', 'sets', 'the', 'table.'], 'He sets the table.'], [['She', 'washes', 'the', 'dishes.'], 'She washes the dishes.'], [['They', 'feed', 'the', 'fish.'], 'They feed the fish.']], page=29, h='Make three sentences.', ar='رتِّبْ لتكوِّنَ جملًا'),
            check([['choose a verb and say two forms of it (example: take / takes).', 'أذكرُ صيغتين للفعل'], ['chant the Chores chant.', 'أنشدُ الأنشودة']], page=29),
        ]),
        lesson('u4c', 'Rhythms and Reading', 'الأناشيد والقراءة', (30, 31), unit_t=ut, badge='🤖', cast=CAST, wbp=(WB(29), WB(30)), learn=[
            chant('Clever Robot', ['I have a little robot,', 'The smartest ever seen.', 'He washes my dishes,', 'And keeps the house clean.', 'He bakes my bread,', 'And makes me a drink.', 'He sits by the fire,', 'And gives me a smile.'], page=30, h='Listen and chant with actions. Point and read by yourself.', ar='استمعْ وأنشِدْ مع الحركات'),
            read('What Are They Doing Now?', ['What is the good helper doing now?', 'She usually vacuums and cleans up her room', 'Early in the morning or in the afternoon!', 'What is she doing now?', "She's watching TV and eating a snack.", 'Her room is clean, her chores all done!', 'What is the good helper doing now?', 'He usually feeds the fish and goes shopping', 'Early in the morning or in the afternoon!', 'What is he doing now?', "He's playing games and sitting back.", 'The fish is full, his chores all done!'], page=31, h='Write each phrase in the right place. Listen and check.', ar='استمعْ واقرأ'),
        ], practice=[
            blank([['She usually', 'her room.', 'vacuums and cleans up', None], ["She's", 'a snack.', 'watching TV and eating', None], ['He usually', 'shopping.', 'feeds the fish and goes', None], ["He's", 'back.', 'playing games and sitting', None]], bank=['vacuums and cleans up', 'feeds the fish and goes', 'playing games and sitting', 'watching TV and eating'], page=31, h='Write each phrase in the right place.', ar='ضعْ كلَّ عبارةٍ في مكانِها'),
            check([['read the Clever Robot chant by myself.', 'أقرأُ الأنشودةَ بنفسي'], ['complete What Are They Doing Now? and say it.', 'أكملُ النصَّ وأقولُه']], page=31),
        ]),
        lesson('u4d', 'Phonics: ar, or, er', 'الأصوات', (32, 33), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(31), WB(32)), learn=[
            abc([['ar', 'car', '🚗', '/ar/'], ['or', 'fork', '🍴', '/or/'], ['er', 'teacher', '👩‍🏫', '/er/']], page=32, h='Listen, point, and say.', ar='استمعْ إلى صوتِ كلِّ مقطع'),
            advice("Don't put off until tomorrow what you can do today.", 'لا تؤجّلْ عملَ اليومِ إلى الغد', page=32),
            dialog([['B1', 'How do you spell teacher?'], ['B2', 't - e - a - c - h - e - r'], ['B1', 'How do you spell fork?'], ['B2', 'f - o - r - k']], page=33, h='Spelling Bee: Can you listen to the word and then spell it?', ar='مسابقةُ التهجئة'),
        ], practice=[
            blank([['He is playing with a toy c', '.', 'ar', ['ar', 'or', 'er'], '🚗', 'He is playing with a toy car.'], ['There is a horse on the f', 'm.', 'ar', ['ar', 'or', 'er'], '🐴', 'There is a horse on the farm.'], ['She is a doct', '.', 'or', ['or', 'ar', 'er'], '👩‍⚕️', 'She is a doctor.'], ['Judy has three broth', 's.', 'er', ['er', 'ar', 'or'], '👦', 'Judy has three brothers.'], ['Do you have a sist', '?', 'er', ['er', 'or', 'ar'], '👧', 'Do you have a sister?'], ['They like to play in the p', 'k.', 'ar', ['ar', 'or', 'er'], '🌳', 'They like to play in the park.'], ['He is eating with a f', 'k.', 'or', ['or', 'ar', 'er'], '🍴', 'He is eating with a fork.'], ["It's d", 'k at night.', 'ar', ['ar', 'or', 'er'], '🌙', "It's dark at night."]], page=32, h='Read and write ar, or, or er.', ar='اكتبْ ar أو or أو er'),
            spell([['teacher', '👩‍🏫'], ['fork', '🍴'], ['car', '🚗'], ['farm', '🚜']], page=33, h='Spelling Bee', ar='مسابقةُ التهجئة'),
            check([['read and write words with ar; car, er; teacher, and or; fork.', 'أقرأُ وأكتبُ كلماتٍ بهذه المقاطع'], ['write and spell words with ar, er, and or by myself.', 'أكتبُ وأتهجّى كلماتٍ بها']], page=33),
        ]),
    ]

def U5():
    ut = 'Unit 5 · Yesterday and Today'
    return [
        lesson('u5a', 'Finding Out Time', 'لنتعرّف', (34, 35), unit_t=ut, badge='⏰', cast=CAST, wbp=(WB(33), WB(34)), learn=[
            words([["one o'clock", '🕐', 'الواحدة'], ["two o'clock", '🕑', 'الثانية'], ["three o'clock", '🕒', 'الثالثة'], ["four o'clock", '🕓', 'الرابعة'], ["five o'clock", '🕔', 'الخامسة'], ["six o'clock", '🕕', 'السادسة'], ["seven o'clock", '🕖', 'السابعة'], ["eight o'clock", '🕗', 'الثامنة'], ["nine o'clock", '🕘', 'التاسعة'], ["ten o'clock", '🕙', 'العاشرة'], ["eleven o'clock", '🕚', 'الحادية عشرة'], ["twelve o'clock", '🕛', 'الثانية عشرة']], page=34, h='Listen and practice saying the times.', ar='استمعْ وتدرّبْ على قولِ الوقت'),
            dialog([['G1', 'What time do you get up in the morning?'], ['G2', "I usually get up at six o'clock."], ['G1', 'What time did you get up yesterday?'], ['G2', "Yesterday, I got up at seven o'clock."], ['G1', 'What time do you go to bed?'], ['G2', 'I usually go to bed at nine thirty.'], ['G1', 'What time did you go to bed yesterday?'], ['G2', "Yesterday, I went to bed at ten o'clock."]], page=34, h='Small Talk: Ask your partner and get the real answers.', ar='اسألْ زميلَك'),
        ], practice=[
            check([["tell the time from one o'clock to twelve o'clock (on the hour).", 'أقولُ الوقتَ بالساعاتِ الكاملة'], ['ask about bedtime using usually and yesterday.', 'أسألُ عن موعدِ النومِ باستخدامِ usually وyesterday']], page=35),
        ]),
        lesson('u5b', 'Grammar in Action', 'القواعد في سياق', (36, 37), unit_t=ut, badge='🧩', cast=CAST, wbp=(WB(35), WB(36)), learn=[
            dialog([['A', 'get up'], ['B', 'got up'], ['A', 'eat lunch'], ['B', 'ate lunch'], ['A', 'come home'], ['B', 'came home'], ['A', 'do my homework'], ['B', 'did my homework'], ['A', 'take a bath'], ['B', 'took a bath'], ['A', 'go to bed'], ['B', 'went to bed']], page=36, h='Listen and practice saying the words in pairs.', ar='تدرّبوا في أزواج: الحاضر والماضي'),
            words([['get up', '🛏️', 'يستيقظ'], ['eat lunch', '🍱', 'يتناول الغداء'], ['come home', '🏠', 'يعود إلى البيت'], ['do my homework', '📝', 'أحلّ واجبي'], ['take a bath', '🛁', 'يستحم'], ['go to bed', '😴', 'يذهب إلى النوم']], page=36, h='Listen, point, and chant.', ar='استمعْ وأشِرْ وأنشِد'),
            words([['a quarter past seven', '🕢', 'السابعة والربع'], ['half past twelve', '🕧', 'الثانية عشرة والنصف'], ["three o'clock", '🕒', 'الثالثة'], ['a quarter to nine', '🕣', 'التاسعة إلا ربعًا']], page=39, h='What Time Is It?', ar='كم الساعة؟'),
        ], practice=[
            match(['get up', 'eat lunch', 'come home', 'do my homework', 'take a bath', 'go to bed'], ['got up', 'ate lunch', 'came home', 'did my homework', 'took a bath', 'went to bed'], page=36, h='usually → yesterday: match.', ar='صِلِ الفعلَ بماضيه'),
            check([['say two past tense sentences using yesterday.', 'أقولُ جملتين في الماضي'], ['look at a clock and say what time it is.', 'أنظرُ إلى الساعةِ وأقولُ الوقت']], page=37),
        ]),
        lesson('u5c', 'Rhythms and Reading', 'الأناشيد والقراءة', (38, 39), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(37), WB(38)), learn=[
            chant('What Time Do You Do It?', ["At six o'clock, I jump out of bed", 'And brush my teeth.', "At one o'clock, I finish school", 'And ride the bus home.', "At two o'clock, I eat my lunch", 'And meet my friends.', "At ten o'clock, I jump into bed", 'And dream a lot!'], page=38, h='Listen, chant, and do. Point and read by yourself.', ar='استمعْ وأنشِدْ ومثِّل'),
            fun('Action Game', ['At a quarter past seven, I jump out of bed!'], page=39, h='Can you mime what you do at these times?', ar='مثِّلْ ما تفعلُه في هذه الأوقات'),
        ], practice=[
            mcq([["At six o'clock, I ___.", ['jump out of bed', 'eat my lunch', 'finish school'], 0], ["At one o'clock, I ___.", ['finish school', 'jump into bed', 'brush my teeth'], 0], ["At two o'clock, I ___.", ['eat my lunch', 'jump out of bed', 'dream a lot'], 0], ["At ten o'clock, I ___.", ['jump into bed', 'eat my lunch', 'ride the bus home'], 0]], h='Complete from the chant.', ar='أكملْ من الأنشودة'),
            check([['chant the What Time Do You Do It? chant.', 'أنشدُ الأنشودة'], ['point to and read the What Time Do You Do It? chant by myself.', 'أقرأُ الأنشودةَ بنفسي']], page=39),
        ]),
        lesson('u5d', 'Phonics: nk, ng, ck', 'الأصوات', (40, 41), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(39), WB(40)), learn=[
            abc([['nk', 'think', '🤔', '/nk/'], ['ng', 'ring', '💍', '/ng/'], ['ck', 'rock', '🪨', '/ck/']], page=40, h='Listen, point, and say.', ar='استمعْ إلى صوتِ كلِّ مقطع'),
            words([['clock', '🕰️', 'ساعة'], ['spring', '🌸', 'الربيع'], ['think', '🤔', 'يفكّر'], ['swing', '🛝', 'أرجوحة'], ['drink', '🥤', 'يشرب'], ['ink', '🖋️', 'حبر'], ['bank', '🏦', 'بنك'], ['wing', '🪽', 'جناح']], page=40, h='Listen, number, and write nk, ng, or ck.', ar='استمعْ واكتب'),
            advice('Early to sleep, early to rise, makes you healthy and wise.', 'النومُ المبكّرُ والاستيقاظُ المبكّرُ يجعلانِك صحيحًا حكيمًا', page=40),
        ], practice=[
            blank([['clo', '', 'ck', ['ck', 'ng', 'nk'], '🕰️', 'clock'], ['spri', '', 'ng', ['ng', 'nk', 'ck'], '🌸', 'spring'], ['thi', '', 'nk', ['nk', 'ng', 'ck'], '🤔', 'think'], ['swi', '', 'ng', ['ng', 'ck', 'nk'], '🛝', 'swing'], ['dri', '', 'nk', ['nk', 'ng', 'ck'], '🥤', 'drink'], ['wi', '', 'ng', ['ng', 'nk', 'ck'], '🪽', 'wing']], page=40, h='Write nk, ng, or ck.', ar='اكتبْ nk أو ng أو ck'),
            check([['say, spell, and write words that end in ng; spring, nk; think, ck; clock.', 'أنطقُ وأتهجّى وأكتب'], ['write one word starting with each of the following, sh, ch, ph, and wh, and read them.', 'أكتبُ كلمةً تبدأُ بـ sh وch وph وwh']], page=41),
        ]),
    ]

def U6():
    ut = 'Unit 6 · Jobs'
    JOBS = [['astronaut', '👨‍🚀', 'رائد فضاء'], ['reporter', '🎤', 'مراسل'], ['architect', '📐', 'مهندس معماري'], ['pilot', '👨‍✈️', 'طيّار'], ['nurse', '👩‍⚕️', 'ممرّضة'], ['engineer', '👷', 'مهندس'], ['cook', '👨‍🍳', 'طاهٍ'], ['diver', '🤿', 'غوّاص'],
            ['teacher', '👩‍🏫', 'معلّم'], ['computer technician', '👨‍💻', 'فنّي حاسوب'], ['firefighter', '👨‍🚒', 'رجل إطفاء'], ['businessman', '💼', 'رجل أعمال'], ['housewife', '🏡', 'ربّة منزل'], ['lawyer', '⚖️', 'محامٍ'], ['doctor', '👨‍⚕️', 'طبيب']]
    return [
        lesson('u6a', 'Finding Out Time', 'لنتعرّف', (42, 43), unit_t=ut, badge='👩‍⚕️', cast=CAST, wbp=(WB(41), WB(42)), learn=[
            words(JOBS, page=42, h='Listen and practice the words.', ar='استمعْ وتدرّبْ على أسماءِ المهن'),
            dialog([['B1', "What's your dad's name?"], ['B2', "My dad's name is Omar."], ['B1', 'What does he do?'], ['B2', "He's a pilot."]], page=43, h='Can you interview your friends?', ar='أجرِ مقابلةً مع زملائك'),
        ], practice=[
            check([['do an interview about jobs with a partner.', 'أجري مقابلةً عن المهن'], ["say my dad's job.", 'أذكرُ مهنةَ والدي']], page=43),
        ]),
        lesson('u6b', 'Grammar in Action', 'القواعد في سياق', (44, 45), unit_t=ut, badge='🚀', cast=CAST, wbp=(WB(43), WB(44)), learn=[
            dialog([['A', "Who's he?"], ['B', "He's Abdullah."], ['A', 'What does he do?'], ['B', "He's the pilot."], ['A', 'Where does he work?'], ['B', 'In a station.'], ['A', 'In the train station?'], ['B', 'No, in the space station!'], ['A', "Who's he?"], ['B', "He's Faisal."], ['A', 'What does he do?'], ['B', "He's a doctor."], ['A', 'Where does he work?'], ['B', 'In a hospital.'], ['A', 'In the city hospital?'], ['B', 'No, in the space hospital.'], ['A', 'Who are they?'], ['B', "They're Ali and Omar."], ['A', 'What do they do?'], ['B', "They're the cooks."], ['A', 'Where do they work?'], ['B', 'In a restaurant.'], ['A', 'In the fast-food restaurant?'], ['B', 'No, in the space restaurant.']], page=44, title='Space Station Crew', h='Listen and chant in pairs.', ar='استمعوا وأنشِدوا في أزواج'),
            words([['They put out fires.', '🚒', 'يطفئون الحرائق'], ['They fly planes.', '✈️', 'يقودون الطائرات'], ['He helps sick people.', '🏥', 'يساعد المرضى']], page=45, v='n', h='What Do They Do? Listen and match jobs and places.', ar='ماذا يعملون؟'),
        ], practice=[
            match(['firefighters', 'pilots', 'a doctor', 'cooks'], ['They put out fires.', 'They fly planes.', 'He helps sick people.', 'They work in a restaurant.'], page=45, h='Match jobs and what they do.', ar='صِلِ المهنةَ بعملِها'),
            mcq([['Where does a doctor work?', ['In a hospital.', 'In a restaurant.', 'In a station.'], 0], ['Where do cooks work?', ['In a restaurant.', 'In a hospital.', 'In a school.'], 0]], h='Choose.', ar='اختر'),
            check([['chant the Space Station Crew chant.', 'أنشدُ الأنشودة'], ['say two jobs and what they do.', 'أذكرُ مهنتين وعملَهما']], page=45),
        ]),
        lesson('u6c', 'Rhythms and Reading', 'الأناشيد والقراءة', (46, 47), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(45), WB(46)), learn=[
            chant('When I Grow Up', ['When I grow up, I want to be a designer.', 'When I grow up, I want to be a baker.', 'When I grow up, I want to be a TV reporter.', 'When I grow up, I want to be a scientist.', 'When I grow up, I want to be a writer.', 'When I grow up, I want to be a doctor.', 'When I grow up, I want to be a presenter.', 'When I grow up, I want to be a teacher.'], page=46, h='Listen, chant, and do. Point and read by yourself.', ar='استمعْ وأنشِدْ ومثِّل'),
            words([['designer', '🎨', 'مصمّم'], ['baker', '🥖', 'خبّاز'], ['TV reporter', '📺', 'مراسل تلفزيوني'], ['scientist', '🔬', 'عالِم'], ['writer', '✍️', 'كاتب'], ['presenter', '🎙️', 'مقدّم برامج']], page=46),
            dialog([['B1', 'Where do you want to work?'], ['B2', 'In different countries.'], ['B1', 'What do you want to do?'], ['B2', 'I want to travel and meet people.'], ['B1', 'Do you want to learn many languages?'], ['B2', 'Yes.'], ['B1', 'Do you like to travel?'], ['B2', 'Yes.']], page=47, h='Job Guessing Game: Listen, circle the answers, and guess what Saeed wants to be.', ar='لعبةُ تخمينِ المهنة'),
        ], practice=[
            write(prompt='When I grow up, I want to be …', ideas=['When I grow up,', 'I want to be', 'a doctor.', 'a teacher.', 'a pilot.', 'a scientist.'], model='When I grow up, I want to be a scientist.', h='Write about you.', ar='اكتبْ ماذا تريدُ أن تكون'),
            check([['point to and read the Jobs chant by myself.', 'أقرأُ الأنشودةَ بنفسي'], ['talk about what someone wants to be when he/she grows up.', 'أتحدّثُ عمّا يريدُ أن يكونَه شخصٌ ما']], page=47),
        ]),
        lesson('u6d', 'Phonics: -s / -es, kn, gh', 'الأصوات', (48, 49), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(47), WB(48)), learn=[
            words([['reads', '📖', 'يقرأ'], ['walks', '🚶', 'يمشي'], ['teaches', '👩‍🏫', 'يعلّم'], ['sleeps', '😴', 'ينام'], ['eats', '🍽️', 'يأكل'], ['brushes', '🪥', 'يفرّش'], ['comes', '🏠', 'يأتي'], ['washes', '🧽', 'يغسل'], ['cleans', '🧹', 'ينظّف'], ['folds', '👕', 'يطوي'], ['goes', '➡️', 'يذهب'], ['plays', '⚽', 'يلعب'], ['watches', '📺', 'يشاهد'], ['runs', '🏃', 'يركض'], ['catches', '🧤', 'يمسك']], page=48, h='Listen, say, and number. Then read: /z/, /s/, /iz/', ar='نطقُ -s و -es'),
            abc([['kn', 'knife', '🔪', '/kn/'], ['gh', 'night', '🌙', '/gh/']], page=48, h='kn and gh', ar='الحرفُ الصامت'),
            words([['knob', '🚪', 'مقبض'], ['knock', '✊', 'يطرق'], ['knee', '🦵', 'ركبة'], ['knife', '🔪', 'سكين'], ['night', '🌙', 'ليل'], ['light', '💡', 'ضوء'], ['right', '✅', 'صحيح']], page=48, h='Listen, say, and match. Then write kn or gh.', ar='استمعْ واكتبْ kn أو gh'),
            advice('Winners work hard.', 'الفائزون يعملون بجد', page=48),
            chant('One Thousand Stars', ['I like to count the stars at night', 'Ten at a time,', 'Ten, twenty, thirty,', 'Forty, fifty, sixty,', 'Seventy, eighty, ninety,', 'ONE HUNDRED!', "Let's count together!", 'A hundred at a time!', 'One hundred, two hundred,', 'Three hundred, four…', 'Four hundred, five hundred,', 'Six hundred, seven…', 'Seven hundred, eight hundred,', 'Nine hundred…', 'ONE THOUSAND stars at night!'], page=49, h='Listen and point to the numbers. Then chant.', ar='استمعْ وأشِرْ إلى الأعدادِ ثم أنشِد'),
        ], practice=[
            sort(['/z/ reads', '/s/ walks', '/iz/ teaches'], [['reads', 0], ['comes', 0], ['cleans', 0], ['folds', 0], ['goes', 0], ['plays', 0], ['runs', 0], ['walks', 1], ['sleeps', 1], ['eats', 1], ['teaches', 2], ['brushes', 2], ['washes', 2], ['watches', 2], ['catches', 2]], page=48, h='Listen, say, and number: /z/, /s/, or /iz/?', ar='صنِّفْ حسبَ نطقِ النهاية'),
            blank([['', 'ob', 'kn', ['kn', 'gh'], '🚪', 'knob'], ['', 'ock', 'kn', ['kn', 'gh'], '✊', 'knock'], ['', 'ee', 'kn', ['kn', 'gh'], '🦵', 'knee'], ['', 'ife', 'kn', ['kn', 'gh'], '🔪', 'knife'], ['ni', 't', 'gh', ['gh', 'kn'], '🌙', 'night'], ['li', 't', 'gh', ['gh', 'kn'], '💡', 'light'], ['ri', 't', 'gh', ['gh', 'kn'], '✅', 'right']], page=48, h='Write kn or gh.', ar='اكتبْ kn أو gh'),
            check([['spell and write words with kn; knife, gh; night and verbs ending in s or es.', 'أتهجّى وأكتبُ كلماتٍ بـ kn وgh'], ['count up to one thousand.', 'أعدُّ حتى ألف']], page=49),
        ]),
    ]

def PHONICS():
    al = [['a', 'apple', '🍎'], ['b', 'bear', '🐻'], ['c', 'cow', '🐄'], ['d', 'duck', '🦆'], ['e', 'egg', '🥚'], ['f', 'fish', '🐟'], ['g', 'goat', '🐐'], ['h', 'hat', '👒'], ['i', 'ink', '🖋️'],
          ['j', 'jet', '✈️'], ['k', 'kiwi', '🥝'], ['l', 'lion', '🦁'], ['m', 'monkey', '🐒'], ['n', 'nest', '🪺'], ['o', 'octopus', '🐙'], ['p', 'parrot', '🦜'], ['q', 'quilt', '🛏️'], ['r', 'rabbit', '🐇'],
          ['s', 'sun', '☀️'], ['t', 'tiger', '🐯'], ['u', 'umbrella', '☂️'], ['v', 'vase', '🏺'], ['w', 'wolf', '🐺'], ['x', 'fox', '🦊'], ['y', 'yard', '🏡'], ['z', 'zebra', '🦓']]
    return [
        lesson('pp1', 'Phonics Practice: ee, ea, ie · ai, ay, a_e', 'تدريبات الأصوات (١)', (50, 51), badge='🔤', cast=CAST, learn=[
            chant('Piece of Cake!', ['B-e-a-c-h says beach.', 'But head says head.', 'Sneaker says sneaker.', 'But sweater, sweater!', 'Treasure says treasure.', 'And bear says bear.', 'But steak says steak.', 'And so does break!', "It's not a mistake.", 'Piece of cake!'], page=50, h='Listen, point, and say. Then say and mime.', ar='استمعْ وقُلْ ومثِّل'),
            words([['sleep', '😴', 'ينام'], ['read', '📖', 'يقرأ'], ['tie', '👔', 'ربطة عنق'], ['beach', '🏖️', 'شاطئ'], ['pie', '🥧', 'فطيرة'], ['cheese', '🧀', 'جبن'], ['team', '👥', 'فريق'], ['seal', '🦭', 'فقمة'], ['sheep', '🐑', 'خروف'], ['peach', '🍑', 'خوخ']], page=50, h='Words with ee, ea, ie', ar='كلمات بـ ee وea وie'),
            chant('A Rainy Day', ["It's a rainy day today.", 'Stay in and play!', "It's a rainy Saturday.", "Let's play I say!", 'The snails are out.', "They're big and fat!", "It's a rainy day today.", 'A rainy Saturday!', 'So fresh, so cool …'], page=51, h='Listen, point, and say. Circle all the words with ai and ay.', ar='استمعْ وابحثْ عن ai وay'),
            words([['train', '🚆', 'قطار'], ['day', '☀️', 'يوم'], ['tape', '📼', 'شريط'], ['snail', '🐌', 'حلزون'], ['May', '📅', 'مايو'], ['crayon', '🖍️', 'قلم تلوين'], ['chain', '⛓️', 'سلسلة'], ['raincoat', '🧥', 'معطف مطر'], ['cake', '🎂', 'كعكة'], ['play', '⚽', 'يلعب'], ['tail', '🦊', 'ذيل']], page=51, h='Words with ai, ay, and a_e', ar='كلمات بـ ai وay وa_e'),
        ], practice=[
            mcq([['🏖️ beech / beach / bead / bid', ['beach', 'beech', 'bead', 'bid'], 0], ['🥧 pay / pine / pie / pin', ['pie', 'pay', 'pine', 'pin'], 0], ['🧀 tease / cheese / chess / close', ['cheese', 'tease', 'chess', 'close'], 0], ['👥 meat / team / mat / met', ['team', 'meat', 'mat', 'met'], 0], ['🦭 sell / less / seal / sale', ['seal', 'sell', 'less', 'sale'], 0], ['🐑 ship / shape / sheep / heap', ['sheep', 'ship', 'shape', 'heap'], 0], ['🍑 patch / cheap / pitch / peach', ['peach', 'patch', 'cheap', 'pitch'], 0]], nosay=True, page=50, h='Look at the picture and circle the right word. Then listen and check.', ar='انظرْ إلى الصورةِ واخترِ الكلمة'),
            sort(['ai', 'ay', 'a_e'], [['train', 0], ['snail', 0], ['chain', 0], ['raincoat', 0], ['tail', 0], ['day', 1], ['May', 1], ['crayon', 1], ['play', 1], ['tape', 2], ['cake', 2]], page=51, h='Look at the pictures and write ai, ay, or a_e.', ar='صنِّف'),
        ]),
        lesson('pp2', 'Phonics Practice: ow, oa, oe · ie, ue, ui · ow, ou, oi, oy', 'تدريبات الأصوات (٢)', (52, 54), badge='🔤', cast=CAST, learn=[
            chant('Picnic', ["Oh, no! She can't go!", 'She fell down and broke her toe.', "She's hugging her pillow,", "She's feeling low.", "She'll miss the picnic!", 'Oh, no! Oh, no!', 'She fell down and broke her toe,', "Oh, no! She can't go!"], page=52, h='Listen, point, and say. Then say and mime.', ar='استمعْ وقُلْ ومثِّل'),
            words([['snow', '❄️', 'ثلج'], ['boat', '⛵', 'قارب'], ['toe', '🦶', 'إصبع القدم'], ['window', '🪟', 'نافذة'], ['Joe', '👦', 'جو'], ['pillow', '🛏️', 'وسادة'], ['goat', '🐐', 'ماعز']], page=52, h='Words with ow, oa, oe', ar='كلمات بـ ow وoa وoe'),
            words([['pie', '🥧', 'فطيرة'], ['fruit', '🍓', 'فاكهة'], ['tie', '👔', 'ربطة عنق'], ['blue', '🟦', 'أزرق'], ['juice', '🧃', 'عصير'], ['Tuesday', '📅', 'الثلاثاء'], ['suit', '🤵', 'بدلة']], page=53, h='Words with ie, ue, ui', ar='كلمات بـ ie وue وui'),
            read('', ['Joe likes apples. Joe likes bananas. Joe likes grapes. He likes all kinds of fruit.', 'He is eating apple pie and drinking a glass of juice.', 'He is wearing a blue suit.', 'He looks very cool!'], page=53, h='Listen and write.', ar='استمعْ واقرأ'),
            words([['cow', '🐄', 'بقرة'], ['house', '🏠', 'بيت'], ['coin', '🪙', 'عملة'], ['toy', '🪀', 'لعبة'], ['point', '👉', 'يشير'], ['flower', '🌸', 'زهرة'], ['mouse', '🐭', 'فأر'], ['thousand', '🔢', 'ألف'], ['boy', '👦', 'ولد'], ['clown', '🤡', 'مهرّج'], ['cloud', '☁️', 'غيمة'], ['brown', '🟫', 'بني']], page=54, h='Words with ow, ou, oi, oy', ar='كلمات بـ ow وou وoi وoy'),
        ], practice=[
            mcq([['🎨 paint / point / pin / pond', ['point', 'paint', 'pin', 'pond'], 0], ['🌸 lower / clover / flower / follow', ['flower', 'lower', 'clover', 'follow'], 0], ['🐭 mouse / moose / mouth / mount', ['mouse', 'moose', 'mouth', 'mount'], 0], ['🔢 1000: thorough / sandstorm / husband / thousand', ['thousand', 'thorough', 'sandstorm', 'husband'], 0], ['👦 toy / boy / yolk / boil', ['boy', 'toy', 'yolk', 'boil'], 0], ['🤡 down / lawn / clown / clone', ['clown', 'down', 'lawn', 'clone'], 0], ['☁️ loud / cloud / clone / clawed', ['cloud', 'loud', 'clone', 'clawed'], 0], ['🟫 brown / brand / row / bran', ['brown', 'brand', 'row', 'bran'], 0]], nosay=True, page=54, h='Look at the picture and circle the right word. Then listen and check.', ar='انظرْ إلى الصورةِ واخترِ الكلمة'),
            blank([['He likes all kinds of', '.', 'fruit', ['fruit', 'juice', 'suit']], ['He is drinking a glass of', '.', 'juice', ['juice', 'fruit', 'pie']], ['He is wearing a blue', '.', 'suit', ['suit', 'tie', 'pie']]], page=53, h='Listen and write.', ar='أكمل'),
        ]),
        lesson('pp3', 'Phonics Practice: cl, cr · ar, or, er · ur, ir', 'تدريبات الأصوات (٣)', (55, 57), badge='🔤', cast=CAST, learn=[
            chant("If you're happy …", ["If you're happy and you know it,", 'Clap your hands.', "If you're happy and you know it,", 'Then your face will surely show it.', "If you're sad and you know it,", 'Cry and cry.'], page=55, h='Read, listen, and chant.', ar='اقرأْ واستمعْ وأنشِد'),
            words([['crab', '🦀', 'سرطان البحر'], ['clothes', '👕', 'ملابس'], ['crayon', '🖍️', 'قلم تلوين'], ['crown', '👑', 'تاج'], ['cloud', '☁️', 'غيمة'], ['cry', '😢', 'يبكي']], page=55, h='Words with cl, cr', ar='كلمات بـ cl وcr'),
            words([['shark', '🦈', 'قرش'], ['car', '🚗', 'سيارة'], ['work', '💼', 'عمل'], ['doctor', '👨‍⚕️', 'طبيب'], ['brothers', '👬', 'إخوة'], ['scarf', '🧣', 'وشاح'], ['sister', '👧', 'أخت']], page=56, h='Words with ar, or, er', ar='كلمات بـ ar وor وer'),
            read('', ['There is a horse and a purple turtle on the farm.', 'The bird in the park is wearing a shirt.', '"Hello!" said the horse. "Chirp, chirp," answered the bird.'], page=57, h='Words with ar, or, ur, ir: read.', ar='اقرأ'),
        ], practice=[
            sort(['cl', 'cr'], [['clothes', 0], ['cloud', 0], ['crab', 1], ['crayon', 1], ['crown', 1], ['cry', 1]], page=55, h='Listen and write cl or cr.', ar='صنِّفْ: cl أم cr'),
            sort(['ar', 'or', 'er'], [['shark', 0], ['car', 0], ['scarf', 0], ['work', 1], ['doctor', 1], ['brothers', 2], ['sister', 2]], page=56, h='Circle ar, or, or er.', ar='صنِّفْ: ar أم or أم er'),
            mcq([['Read and circle the correct sentence.', ['There is a horse and a purple turtle on the farm.', 'There is a house and a purple turtle on the farm.', 'There is a hose and a purple turtle on the farm.'], 0], ['Read and circle the correct sentence.', ['The bird in the park is wearing a shirt.', 'The bird in the park is wearing shorts.', 'The bard in the park is wearing a shirt.'], 0]], nosay=True, page=57, h='Read and circle the correct sentence.', ar='اخترِ الجملةَ الصحيحة'),
        ]),
        lesson('pp4', 'Phonics Practice: ng, ck, g · silent letters', 'تدريبات الأصوات (٤)', (58, 61), badge='🔤', cast=CAST, learn=[
            words([['ring', '💍', 'خاتم'], ['rock', '🪨', 'صخرة'], ['rug', '🧶', 'سجادة']], page=58, h='Words with ng, ck, and g', ar='كلمات بـ ng وck وg'),
            chant('Going Camping', ["He's going camping.", "He's packing his backpack.", 'His cousins are coming.', 'To pick him up!', "He's packing his socks.", "He's taking his books.", 'His cousins are calling.', "He's tying his shoes!", 'Oh! Where are his keys?', 'He has to unpack.', 'And look in the bag!', "They're going camping.", 'He runs out and back!'], page=58, h='Listen, point, and say. Then say and mime.', ar='استمعْ وقُلْ ومثِّل'),
            chant('To the Market', ['Monday morning is market day.', 'I go to the market for...', 'One fish, for two fish,', 'Three eggs, for four eggs.', 'Five plums, for six plums.', 'Seven cookies, for eight cookies.', 'Nine pies, for ten pies.', 'And bring them back home to eat.', 'Monday morning was market day.', 'I went to the market to buy food.', 'But I ate it all.', 'Now I have a tummyache!'], page=59, h='Read, listen, and say.', ar='اقرأْ واستمعْ وقُل'),
            words([['sign', '🪧', 'لافتة'], ['night', '🌙', 'ليل'], ['knee', '🦵', 'ركبة'], ['whistle', '🎺', 'صفّارة'], ['architect', '📐', 'مهندس معماري'], ['knife', '🔪', 'سكين']], page=60, h='Words with silent g, gh, k, h', ar='كلمات بحروفٍ صامتة'),
            read('Monday, August 31st', ['Yesterday, my basketball team had a big game.', 'When I tried to catch a fly ball, I crashed into another player and fell on the ground.', 'I twisted my knee and injured my wrist. It really hurt!', 'After the game, I went to the hospital. Luckily, I am okay now.', 'The doctor was very nice, so I will write him a thank-you note.'], page=61, h='Listen and complete.', ar='استمعْ واقرأ'),
        ], practice=[
            blank([['du', '', 'ck', ['ck', 'ng'], '🦆', 'duck'], ['ro', '', 'ck', ['ck', 'ng'], '🪨', 'rock'], ['thi', '', 'ng', ['ng', 'ck'], '🧸', 'thing'], ['wi', '', 'ng', ['ng', 'ck'], '🪽', 'wing'], ['ri', '', 'ng', ['ng', 'ck'], '💍', 'ring'], ['ba', '', 'ck', ['ck', 'ng'], '🔙', 'back']], page=59, h='Listen and write -ng or -ck.', ar='اكتبْ ng أو ck'),
            blank([['I twisted my', 'and injured my wrist.', 'knee', ['knee', 'catch', 'write']], ['When I tried to', 'a fly ball, I fell.', 'catch', ['catch', 'knee', 'write']], ['I will', 'him a thank-you note.', 'write', ['write', 'catch', 'knee']]], page=61, h='Listen and complete.', ar='أكمل'),
        ]),
        lesson('abc', 'Alphabet and Sounds (Review)', 'مراجعة الحروف وأصواتها — إثراء', (50, 50), badge='🔤', cast=CAST, learn=[
            text('<p><b>إثراء:</b> مراجعةٌ لأسماءِ الحروفِ وأصواتِها من A إلى Z (ليست صفحةً في هذا الكتاب).</p>', h='Alphabet Review', ar='مراجعة'),
            abc([[L.upper(), w, p] for L, w, p in al], h='Letter names and sounds', ar='اسمُ كلِّ حرفٍ وصوتُه وكلمةٌ تبدأُ به', jingle=[f'{L.upper()} says /{L}/, /{L}/, {w}.' for L, w, p in al], jingleT='Phonics Jingle'),
        ]),
    ]

UNITS = [
    dict(n=1, t="It's Nice to Meet You!", ar='تشرّفتُ بمعرفتِك', c='#e0592a', p=[2, 9], items=U1()),
    dict(n=2, t='Sea Animals', ar='حيواناتُ البحر', c='#1f7ae0', p=[10, 17], items=U2()),
    dict(n=3, t='Sports and Activities', ar='الرياضاتُ والأنشطة', c='#2f8f4a', p=[18, 25], items=U3()),
    dict(n=4, t='Chores', ar='الأعمالُ المنزليّة', c='#8a3ab8', p=[26, 33], items=U4()),
    dict(n=5, t='Yesterday and Today', ar='الأمسُ واليوم', c='#c8102e', p=[34, 41], items=U5()),
    dict(n=6, t='Jobs', ar='المهن', c='#0f8b8d', p=[42, 49], items=U6()),
    dict(n=0, t='Phonics Practice', ar='تدريباتُ الأصوات', c='#d6457a', p=[50, 61], items=PHONICS()),
]
TOC_EXTRA = [
    {'t': 'مراجع الكتاب', 'items': [['Picture Dictionary — القاموس المصوّر', 62], ['Word List — قائمة الكلمات', 66], ['Audio Track Lists', 67]]},
    {'t': 'Workbook — كتاب التمارين', 'items': [["Unit 1: It's Nice to Meet You!", 71], ['Unit 2: Sea Animals', 79], ['Unit 3: Sports and Activities', 87], ['Unit 4: Chores', 95], ['Unit 5: Yesterday and Today', 103], ['Unit 6: Jobs', 111]]},
]
