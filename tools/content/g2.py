"""We Can! Student's Book 2 — Part 1 (الصف الثاني الابتدائي – الفصل الدراسي الأول).
النصوص الإنجليزية منقولة من صفحات الكتاب. أرقام الصفحات المطبوعة (صفحة PDF = المطبوعة + 6)."""
from dsl import *

META = dict(
    title='We Can! 2 – الإنجليزي – الصف الثاني – الفصل الأول', short='We Can! 2',
    sub='الصفّ الثاني الابتدائيّ · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='الصفّ الثاني الابتدائيّ · الفصل الأوّل',
    label='إنجليزي الثاني', name='We Can! 2', badge='2', off=6, abcId='ph',
    intro='حواراتٌ بأصواتِ شخصيّاتِها، وأناشيد، وكلمات، وأصواتُ الحروفِ ومقاطعُها — استمعْ وردّدْ وتدرّبْ والعبْ. كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['hungry', 'jacket', 'snake', 'strong', 'sour', 'football'], creditTop=69, creditColor='#1a74b8')

CAST = {
    'T': ['Teacher', '#2a6f97', 'T', '👨‍🏫'], 'Ss': ['Students', '#c0571a', 'b1', '🧑‍🤝‍🧑'],
    'Lb': ['Labeeb', '#2f8f4a', 'Lb', '🐨'], 'La': ['Labeeba', '#d6457a', 'La', '🐨'],
    'B1': ['Boy', '#1a74b8', 'b1', '👦'], 'B2': ['Boy', '#7a4ad8', 'b2', '👦'], 'B3': ['Boy', '#c0571a', 'b3', '🧒'],
    'G1': ['Girl', '#e07a1a', 'g1', '👧'], 'G2': ['Girl', '#e0592a', 'g2', '👧'], 'G3': ['Girl', '#2a9d8f', 'g3', '👧'],
    'Joe': ['Joe', '#1a74b8', 'b2', '👦'], 'Adel': ['Adel', '#2f8f4a', 'b1', '👦'], 'Samir': ['Samir', '#7a4ad8', 'b3', '👦'],
    'Ali': ['Ali', '#1a74b8', 'b1', '👦'], 'Hashim': ['Hashim', '#c0571a', 'b2', '👦'], 'Omar': ['Omar', '#7a4ad8', 'b3', '👦'],
}
WB = lambda goal: 63 + goal

def J(L, s1, w1, s2=None, w2=None):
    return f'{L} says /{s1}/, /{s1}/, {w1}.' + (f' And {L} says /{s2}/, /{s2}/, {w2}.' if s2 else '')

def U1():
    ut = 'Unit 1 · Feelings'
    return [
        lesson('u1a', 'Talk Time', 'المحادثة', (4, 5), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(1), WB(2)), learn=[
            dialog([['Lb', 'Hi. How are you?'], ['B1', "I'm great, thanks. And you?"], ['Lb', "I'm fine."]], page=4, h='Listen and point.', ar='استمعْ وأشِر'),
            dialog([['G1', 'Hello!'], ['La', "Hi. It's nice to meet you."], ['G1', "It's nice to meet you, too."]], page=4, h='Practice the talks in pairs.', ar='تدرّبْ مع زميلك'),
            text('<ol class="en" dir="ltr" style="font-size:18px"><li>Use lots of facial expressions, like big smiles.</li><li>Use your body to make gestures.</li><li>Talk with a strong voice.</li><li>Keep eye contact when you speak to someone.</li></ol>', h='Remember the Big Four', ar='تذكّرِ القواعدَ الأربع: ابتسم، استخدمْ جسدَك، تكلّمْ بصوتٍ واضح، انظرْ إلى محدّثك', page=4),
            dialog([['B1', 'Hello! How are you?'], ['T', "I'm great!"], ['B1', "I'm first!"], ['B2', "I'm second!"], ['B3', "I'm third!"], ['G1', "I'm fourth!"], ['G2', "I'm fifth!"], ['G3', "I'm finished!"]], page=5, h='Greeting Line: Talk to the teacher and leader.', ar='صفُّ التحيّة'),
        ], practice=[
            order([[['first', 'second', 'third', 'fourth', 'fifth'], 'first second third fourth fifth']], h='Put in order.', ar='رتِّبِ الأعدادَ الترتيبيّة'),
            check([['greet my teacher and ask "How are you?"', 'أحيّي معلّمي وأسألُه عن حالِه'], ['say "I\'m first, second, third …"', 'أقولُ ترتيبي في الصفّ']], page=5),
        ]),
        lesson('u1b', 'Rhythms and Listening', 'الأناشيد والاستماع', (6, 7), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(3), WB(4)), learn=[
            chant("If You're Happy and You Know It", ["If you're happy and you know it,", 'Clap your hands.', "If you're happy and you know it,", 'Clap your hands.', "If you're happy and you know it,", 'Then your face will surely show it,', "If you're happy and you know it,", 'Clap your hands.'], page=6, h='Chant and do.', ar='أنشدْ ونفّذِ الحركة'),
            words([['cap', '🧢', 'قبّعة'], ['clap', '👏', 'يصفّق'], ['lock', '🔒', 'قفل'], ['clock', '🕰️', 'ساعة حائط']], page=6, h='Sounds and Letters: Listen, say, and match.', ar='الأصوات والحروف: c و cl، l و cl'),
            words([['first', 't:1st', 'الأول'], ['second', 't:2nd', 'الثاني'], ['third', 't:3rd', 'الثالث'], ['fourth', 't:4th', 'الرابع'], ['fifth', 't:5th', 'الخامس'], ['sixth', 't:6th', 'السادس'], ['seventh', 't:7th', 'السابع'], ['eighth', 't:8th', 'الثامن'], ['ninth', 't:9th', 'التاسع'], ['tenth', 't:10th', 'العاشر']], page=7, h='Ordinal numbers', ar='الأعداد الترتيبية'),
            dialog([['B1', 'F is the seventh letter of the alphabet.'], ['B2', "No, it's the sixth letter."], ['B1', 'G is the seventh letter.'], ['B2', 'This is fun! Ha-ha!']], page=7, h='Confusion Game: Try and trick your partner!', ar='لعبةُ الحيرة: حاولْ أن تخدعَ زميلك'),
        ], practice=[
            mcq([['A is the ___ letter.', ['first', 'second', 'third'], 0], ['C is the ___ letter.', ['third', 'fifth', 'first'], 0], ['G is the ___ letter.', ['seventh', 'sixth', 'tenth'], 0], ['J is the ___ letter.', ['tenth', 'ninth', 'eighth'], 0]], nosay=True, h='Choose the ordinal number.', ar='اخترِ العددَ الترتيبيَّ الصحيح'),
            check([["chant the If You're Happy and You Know It chant with a partner.", 'أنشدُ الأنشودةَ مع زميلي'], ['play the Confusion Game with a partner and say "sixth, seventh, eighth, …"', 'ألعبُ لعبةَ الحيرةِ وأقولُ الأعدادَ الترتيبيّة']], page=7),
        ]),
        lesson('u1c', 'Words in Action: Feelings', 'الكلمات: المشاعر', (8, 9), unit_t=ut, badge='😊', cast=CAST, wbp=(WB(5), WB(6)), learn=[
            words([["I'm hungry.", '😋', 'أنا جائع'], ["I'm thirsty.", '🥤', 'أنا عطشان'], ["I'm hot.", '🥵', 'أشعر بالحرّ'], ["I'm cold.", '🥶', 'أشعر بالبرد'], ["I'm sleepy.", '😴', 'أنا نعسان'], ["I'm scared.", '😱', 'أنا خائف']], page=8, v='n', h="What's the matter? Listen, point, and say.", ar='ما بك؟ استمعْ وأشِرْ وقُل'),
            dialog([['Lb', "What's the matter?"], ['La', "I'm hungry."]], page=8, h='Practice and do in pairs.', ar='تدرّبْ مع زميلك'),
            dialog([['B1', "What's the matter?"], ['B2', "I'm hungry!"], ['B3', "He's hungry!"], ['B1', 'I got it!'], ['B2', 'Oops!']], page=9, h='Same as the Leader Game: Do the same action as the leader.', ar='لعبةُ القائد'),
        ], practice=[
            check([['act out three feelings.', 'أمثّلُ ثلاثةَ مشاعر'], ['ask a friend "What\'s the matter?"', 'أسألُ زميلي: ما بك؟']], page=9),
        ]),
        lesson('u1d', 'Phonics: a, a_e, i, i_e', 'الأصوات: a و a_e و i و i_e', (10, 11), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(7), WB(8)), learn=[
            abc([['a', 'apple', '🍎', '/a/'], ['a', 'apron', '🥼', '/a_e/'], ['i', 'ink', '🖋️', '/i/'], ['i', 'iron', '🧺', '/i_e/']], page=10, jingle=[J('A', 'a', 'apple', 'a_e', 'apron'), J('I', 'i', 'ink', 'i_e', 'iron')], jmap=[0, 2], h='Listen, point, and say.', ar='استمعْ إلى الصوتِ القصيرِ والطويل'),
            words([['cap', '🧢', 'قبّعة'], ['tap', '🚰', 'صنبور'], ['cape', '🦸', 'عباءة'], ['tape', '📼', 'شريط لاصق'], ['ink', '🖋️', 'حبر'], ['Tim', '👦', 'تيم (اسم)'], ['iron', '🧺', 'مكواة'], ['pine', '🌲', 'صنوبر'], ['pin', '📌', 'دبوس'], ['time', '⏰', 'وقت']], page=10, h='a (cap, tap) and a_e (cape, tape) · i (ink, pin) and i_e (pine, time)', ar='قارنِ الصوتَ القصيرَ بالطويل'),
            advice('A kind word is a form of charity.', 'الكلمةُ الطيّبةُ صدقة — حديثٌ شريف', page=11),
            fun('Phonics Game', ['I says /i_e/, /i_e/, pine.'], page=11, h='Mime and say in pairs.', ar='مثِّلْ وقُلْ مع زميلك'),
        ], practice=[
            sort(['a (short) — cap', 'a_e (long) — cape'], [['hat', 0], ['apple', 0], ['cat', 0], ['cap', 0], ['tap', 0], ['cake', 1], ['vase', 1], ['cape', 1], ['tape', 1]], page=10, h='Listen and number 1 for a and 2 for a_e. Then say.', ar='صنِّفْ: a قصيرة أم a_e طويلة'),
            sort(['i (short) — pin', 'i_e (long) — pine'], [['ink', 0], ['pin', 0], ['Tim', 0], ['pine', 1], ['time', 1], ['iron', 1]], page=10, h='Listen, say, and match.', ar='صنِّفْ: i قصيرة أم i_e طويلة'),
            check([['listen and point to the right pictures and words.', 'أستمعُ وأشيرُ إلى الصورِ والكلماتِ الصحيحة'], ['say, read, and write the sounds for a, apple; a, cape; i, pin; i, pine by myself.', 'أنطقُ وأقرأُ وأكتبُ هذه الأصوات']], page=11),
        ]),
    ]

def U2():
    ut = 'Unit 2 · Things We Wear'
    CL = [['a cap', '🧢', 'قبّعة رياضية'], ['sunglasses', '🕶️', 'نظارة شمسية'], ['a T-shirt', '👕', 'قميص قصير'], ['a jacket', '🧥', 'سترة'], ['jeans', '👖', 'بنطال جينز'],
          ['a hat', '👒', 'قبّعة'], ['a blouse', '👚', 'بلوزة'], ['a sweater', '🧶', 'كنزة صوف'], ['a skirt', '👗', 'تنّورة'], ['shoes', '👟', 'حذاء']]
    return [
        lesson('u2a', 'Talk Time', 'المحادثة', (12, 13), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(9), WB(10)), learn=[
            dialog([['La', 'Hi.'], ['G1', 'Hi, Labeeba.'], ['La', 'Wow! I like your hat!'], ['G1', 'Thank you!']], page=12, h='Listen and point.', ar='استمعْ وأشِر'),
            dialog([['G2', 'Whose hat is this?'], ['La', "It's not mine."], ['G3', "It's mine. Thank you."], ['G2', "You're welcome."]], page=12, h='Practice and act out the talks in pairs.', ar='تدرّبوا ومثِّلوا المحادثة'),
            words([['whose', 't:wh', 'لِمَن'], ['who', 't:wh', 'مَن'], ['what', 't:wh', 'ماذا'], ['white', '⚪', 'أبيض']], page=12, h='Sounds and Letters: Listen, point, and number. Then say.', ar='الأصوات والحروف: wh'),
            chant('', ["Who's wearing white? The girl's wearing white."], page=12, h='Say.', ar='قُل'),
            grammar(["It's my hat. = It's mine.", "It's not my hat. = It's not mine."], page=13),
            dialog([['B1', 'Hey! Whose hat is this?'], ['B2', "It's mine. Thank you."], ['B1', 'Oh!']], page=13, h='Whose … is This? Ask your classmates about people\'s belongings.', ar='لِمَن هذا؟'),
        ], practice=[
            mcq([["It's my hat. It's ___.", ['mine', 'my', 'your'], 0], ['___ hat is this?', ['Whose', 'What', 'Who'], 0], ['Wow! I like your hat!', ['Thank you!', "You're welcome.", "It's not mine."], 0]], h='Choose.', ar='اختر'),
            check([['ask "Whose … is this?"', 'أسألُ: لِمَن هذا؟'], ['meet someone and say "I like your …"', 'أقابلُ شخصًا وأقول: يعجبني …']], page=13),
        ]),
        lesson('u2b', 'Rhythms and Listening', 'الأناشيد والاستماع', (14, 15), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(11), WB(12)), learn=[
            chant('Who is Wearing Green?', ['Green, green, green, green.', 'Who is wearing green today?', 'Green, green, green, green.', 'Who is wearing green?', 'I am wearing green today.', 'Look at me,', 'And you will see,', 'That I am wearing green today.'], page=14, h='Chant and clap the rhythm.', ar='أنشدْ وصفّقْ مع الإيقاع'),
            words([['green', '🟩', 'أخضر'], ['grass', '🌱', 'عشب']], page=14, h='Sounds and Letters: gr', ar='الأصوات والحروف: gr'),
            dialog([['B1', "Who's wearing blue today?"], ['B2', 'I am!'], ['B3', 'He is!'], ['G1', "I'm not!"], ['B1', "You're it!"], ['B2', "I'm it!"]], page=15, h='Clothes Color Basket: Ask about the colors your classmates are wearing.', ar='سلّةُ ألوانِ الملابس'),
            grammar(["Who's = Who is"], page=15),
        ], practice=[
            blank([['The', 'ass is green.', 'gr', ['gr', 'cl', 'bl'], None, 'The grass is green.'], ["It's", 'eat!', 'gr', ['gr', 'pl', 'cl'], None, "It's great!"]], page=14, h='Write the missing letters: The grass is green. It\'s great!', ar='اكتبِ الحرفين الناقصين'),
            check([['chant the Who is Wearing Green? chant.', 'أنشدُ الأنشودة'], ["say three colors that I'm wearing today.", 'أذكرُ ثلاثةَ ألوانٍ ألبسُها اليوم']], page=15),
        ]),
        lesson('u2c', 'Words in Action: Clothes', 'الكلمات: الملابس', (16, 17), unit_t=ut, badge='👕', cast=CAST, wbp=(WB(13), WB(14)), learn=[
            words(CL, page=16, h='Listen, point, and chant.', ar='استمعْ وأشِرْ وأنشِد'),
            chant("I'm wearing …", ["Boys: I'm wearing a cap, sunglasses, a T-shirt, a jacket, and jeans.", "Girls: I'm wearing a hat, a blouse, a sweater, a skirt, and shoes."], page=16, h="Practice saying the chants. Boys chant the boys' clothes. Girls chant the girls' clothes.", ar='الأولادُ ينشدون ملابسَ الأولاد، والبناتُ ملابسَ البنات'),
            dialog([['B1', "I can't remember."], ['B2', 'Once more, please!'], ['B3', 'What?']], page=17, h='Touch the screen: Listen and touch the right picture! Use two hands.', ar='المسِ الصورةَ الصحيحة'),
        ], practice=[
            write(prompt="Name two things you are wearing today: I'm wearing … and … today.", ideas=["I'm wearing", 'a T-shirt', 'a jacket', 'jeans', 'shoes', 'and', 'today.'], model="I'm wearing a T-shirt and jeans today.", h='Write.', ar='اكتبْ ماذا تلبسُ اليوم'),
            check([['say the names of five things that you can wear.', 'أذكرُ خمسةً من الملابس'], ['name two things I am wearing, saying "I\'m wearing ... and ... today."', 'أذكرُ شيئين ألبسُهما اليوم']], page=17),
        ]),
        lesson('u2d', 'Phonics: P and B', 'الأصوات: P و B', (18, 19), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(15), WB(16)), learn=[
            abc([['p', 'parrot', '🦜'], ['p', 'pen', '🖊️'], ['p', 'panda', '🐼'], ['b', 'bear', '🐻'], ['b', 'banana', '🍌'], ['b', 'bed', '🛏️']], page=18, jingle=['P says /p/, /p/, parrot.', 'P says /p/, /p/, pen.', 'P says /p/, /p/, panda.', 'B says /b/, /b/, bear.', 'B says /b/, /b/, banana.', 'B says /b/, /b/, bed.'], jingleT='P and B Jingles', h='Listen, read, and say.', ar='استمعْ واقرأْ وقُل'),
            words([['plane', '✈️', 'طائرة'], ['plate', '🍽️', 'صحن'], ['blue', '🟦', 'أزرق'], ['black', '⬛', 'أسود']], page=18, h='Sounds and Letters: pl and bl', ar='الأصوات والحروف: pl و bl'),
            advice('Dress neatly.', 'البسْ ملابسَ مرتّبة', page=19),
            fun('Does It Move?', ['Parrot. Bear.', 'Pen. Banana.', 'Plane. Blue.', 'Plate. Black.', 'Panda. Bed.', 'Wow! It moves.'], page=19, h='Hold a tissue in front of your mouth and say the words.', ar='ضعْ منديلًا أمامَ فمِك وقُلِ الكلمات: هل يتحرّك؟'),
        ], practice=[
            sort(['p', 'b'], [['parrot', 0], ['pen', 0], ['panda', 0], ['plane', 0], ['plate', 0], ['bear', 1], ['banana', 1], ['bed', 1], ['blue', 1], ['black', 1]], page=19, h='Tell if the words start with p or b.', ar='هل تبدأُ الكلمةُ بـ p أم b؟'),
            blank([['The', 'ate is blue.', 'pl', ['pl', 'bl'], None, 'The plate is blue.'], ['The plate is', 'ue.', 'bl', ['bl', 'pl'], None, 'The plate is blue.']], page=18, h='Write the missing letters: The plate is blue.', ar='اكتبِ الحرفين الناقصين'),
            check([['tell if the words start with p or b.', 'أميّزُ الكلماتِ التي تبدأُ بـ p أو b'], ['say two words that begin with p and two words that begin with b.', 'أقولُ كلمتين بـ p وكلمتين بـ b']], page=19),
        ]),
    ]

def U3():
    ut = 'Unit 3 · Things We Do'
    return [
        lesson('u3a', 'Talk Time', 'المحادثة', (20, 21), unit_t=ut, badge='📞', cast=CAST, wbp=(WB(17), WB(18)), learn=[
            dialog([['Lb', 'Hello. Can I speak to Joe?'], ['Joe', 'Speaking.'], ['Lb', "It's Labeeb. What are you doing?"], ['Joe', "Hi, Labeeb! I'm doing my homework."], ['Lb', "What's your dad doing?"], ['Joe', "He's watching TV."]], page=20, h='Listen and point.', ar='استمعْ وأشِر'),
            words([['phone', '📱', 'هاتف'], ['photo', '🖼️', 'صورة'], ['phonics', '🔤', 'الأصوات'], ['elephant', '🐘', 'فيل']], page=20, h='Sounds and Letters: ph', ar='الأصوات والحروف: ph تُنطَقُ /f/'),
            dialog([['Adel', 'Hello. Can I speak to Samir?'], ['Samir', 'Speaking.'], ['Adel', "It's Adel. What are you doing?"], ['Samir', "Hi, Adel! I'm eating snacks!"], ['Adel', 'Lucky you!']], page=21, h='Telephone Conversation: Call a friend and ask what he or she is doing.', ar='محادثةٌ هاتفيّة'),
        ], practice=[
            blank([['I like the ele', 'ant photo.', 'ph', ['ph', 'f', 'p'], None, 'I like the elephant photo.'], ['I like the elephant', 'oto.', 'ph', ['ph', 'p', 'b'], None, 'I like the elephant photo.']], page=20, h='Write the missing letters: I like the elephant photo.', ar='اكتبِ الحرفين الناقصين'),
            check([['act out the telephone talks with a partner.', 'أمثّلُ المحادثةَ الهاتفيّة'], ['have a telephone conversation in English.', 'أجري محادثةً هاتفيّةً بالإنجليزيّة']], page=21),
        ]),
        lesson('u3b', 'Rhythms and Listening', 'الأناشيد والاستماع', (22, 23), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(19), WB(20)), learn=[
            chant('What Are You Doing?', ['What are you doing?', "I'm doing karate, doing karate, doing karate.", 'What are you doing?', "I'm doing karate, and how about you?", 'What are you doing?', "I'm playing football, playing football, playing football.", 'What are you doing?', "I'm playing football, and how about you?"], page=22, h='Listen and chant. Chant again and do.', ar='استمعْ وأنشِدْ ثم مثِّل'),
            dialog([['T', "I'm playing basketball."], ['B1', "I think it's true."], ['B2', "I think it's false."]], page=23, h='True or False Action Game: Run to the T or F when your teacher does the action.', ar='لعبةُ صحّ أم خطأ'),
        ], practice=[
            check([['chant the What Are You Doing? chant.', 'أنشدُ الأنشودة'], ['play the True or False Action Game with a friend.', 'ألعبُ لعبةَ صحّ أم خطأ']], page=23),
        ]),
        lesson('u3c', 'Words in Action: Things We Do', 'الكلمات: ماذا نفعل؟', (24, 25), unit_t=ut, badge='⚽', cast=CAST, wbp=(WB(21), WB(22)), learn=[
            words([['doing my homework', '📝', 'أحلُّ واجبي'], ['watching TV', '📺', 'أشاهدُ التلفاز'], ['eating snacks', '🍪', 'آكلُ وجبةً خفيفة'], ['doing karate', '🥋', 'أمارسُ الكاراتيه'], ['playing football', '⚽', 'ألعبُ كرةَ القدم'], ['playing computer games', '🎮', 'ألعبُ ألعابَ الحاسوب']], page=24, h="Listen, point, and say. I'm … He's / She's …", ar='استمعْ وأشِرْ وقُل'),
            words([['ring', '💍', 'خاتم'], ['wing', '🪽', 'جناح'], ['speaking', '🗣️', 'يتكلّم']], page=24, h='Sounds and Letters: -ng', ar='الأصوات والحروف: ng'),
            grammar(["I'm playing football. (sports with a ball)", "I'm doing karate. (sports without a ball)"], page=25),
            dialog([['T', "I'm eating snacks!"], ['B1', 'I was first!'], ['B2', 'No, I was!'], ['B3', 'Hey!'], ['B1', 'Oh!']], page=25, h='Card Snap Game: When your teacher says the sentence, hit the card.', ar='لعبةُ البطاقات'),
        ], practice=[
            mcq([['Read and circle: ring / rink / gring', ['ring', 'rink', 'gring'], 0], ['Read and circle: wing / wink / giwn', ['wing', 'wink', 'giwn'], 0], ['Read and circle: speaking / speak / peaking', ['speaking', 'speak', 'peaking'], 0]], nosay=True, page=24, h='Listen, point, and say. Then read and circle.', ar='اقرأْ وضعْ دائرةً على الكلمة'),
            sort(['play …', 'do …'], [['football', 0], ['computer games', 0], ['karate', 1], ['my homework', 1]], h='Play or do?', ar='play أم do؟'),
            check([['play the Card Snap Game with friends.', 'ألعبُ لعبةَ البطاقات'], ['say two things when asked "What are you doing?"', 'أجيبُ عن سؤال: ماذا تفعل؟']], page=25),
        ]),
        lesson('u3d', 'Phonics: T and D', 'الأصوات: T و D', (26, 27), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(23), WB(24)), learn=[
            abc([['t', 'tiger', '🐯'], ['t', 'tomato', '🍅'], ['t', 'telephone', '☎️'], ['d', 'door', '🚪'], ['d', 'doll', '🪆'], ['d', 'duck', '🦆']], page=26, jingle=['T says /t/, /t/, tiger.', 'T says /t/, /t/, tomato.', 'T says /t/, /t/, telephone.', 'D says /d/, /d/, door.', 'D says /d/, /d/, doll.', 'D says /d/, /d/, duck.'], jingleT='T and D Jingles', h='Listen, read, and say.', ar='استمعْ واقرأْ وقُل'),
            words([['tree', '🌳', 'شجرة'], ['truck', '🚚', 'شاحنة'], ['dress', '👗', 'فستان'], ['drink', '🥤', 'مشروب']], page=26, h='Sounds and Letters: tr or dr', ar='الأصوات والحروف: tr و dr'),
            dialog([['B1', 'Where is it?'], ['B2', 'Here it is. I found it!']], page=27, h='Listen and touch the right picture. Play with a partner.', ar='استمعْ والمسِ الصورة'),
            advice("Do what's right.", 'افعلِ الصواب', page=27),
        ], practice=[
            blank([['', 'ee', 'tr', ['tr', 'dr'], '🌳', 'tree'], ['', 'uck', 'tr', ['tr', 'dr'], '🚚', 'truck'], ['', 'ess', 'dr', ['dr', 'tr'], '👗', 'dress'], ['', 'ink', 'dr', ['dr', 'tr'], '🥤', 'drink']], page=26, h='Write tr or dr in the blanks.', ar='اكتبْ tr أو dr'),
            sort(['t', 'd'], [['tiger', 0], ['tomato', 0], ['telephone', 0], ['door', 1], ['doll', 1], ['duck', 1]], h='Tell if the words start with t or d.', ar='هل تبدأُ الكلمةُ بـ t أم d؟'),
            check([['tell if the words start with t or d.', 'أميّزُ t من d'], ['say two words that begin with t or d, and describe things.', 'أقولُ كلماتٍ تبدأُ بـ t أو d']], page=27),
        ]),
    ]

def U4():
    ut = 'Unit 4 · Beautiful Nature'
    return [
        lesson('u4a', 'Talk Time', 'المحادثة', (28, 29), unit_t=ut, badge='🌿', cast=CAST, wbp=(WB(25), WB(26)), learn=[
            dialog([['Lb', "Look! It's a snake!"], ['B1', "It's short!"], ['Lb', "No, it's long!"]], page=28, h='Listen and point.', ar='استمعْ وأشِر'),
            dialog([['B2', "Look! It's a plastic bag!"], ['B3', "It's beautiful!"], ['B2', "No, it's ugly!"]], page=28, h='Practice and act out the talks in pairs.', ar='تدرّبوا ومثِّلوا'),
            words([['snake', '🐍', 'أفعى'], ['shake', '🤝', 'يهزّ / يصافح'], ['snow', '❄️', 'ثلج'], ['show', '🎭', 'يُري / عرض']], page=28, h='Sounds and Letters: sn or sh', ar='الأصوات والحروف: sn و sh'),
            chant('', ['Show me the snake!'], page=28, h='Say.', ar='قُل'),
            dialog([['B1', "Look! It's a plastic bag! It's ugly."], ['B2', 'Look at the beautiful flower.'], ['B3', 'Yes, it is!'], ['B1', "No, it's not!"]], page=29, h='Find Something Beautiful! Look around and find a beautiful or an ugly object.', ar='ابحثْ عن شيءٍ جميل'),
        ], practice=[
            blank([['', 'ake', 'sn', ['sn', 'sh'], '🐍', 'snake'], ['', 'ake', 'sh', ['sn', 'sh'], '🤝', 'shake'], ['', 'ow', 'sn', ['sn', 'sh'], '❄️', 'snow'], ['', 'ow', 'sh', ['sn', 'sh'], '🎭', 'show']], page=28, h='Write sn or sh.', ar='اكتبْ sn أو sh'),
            check([['act out one of the talks about nature.', 'أمثّلُ محادثةً عن الطبيعة'], ['find something beautiful or ugly and say "Look! It\'s a …! It\'s beautiful (or ugly)."', 'أجدُ شيئًا جميلًا أو قبيحًا وأصفُه']], page=29),
        ]),
        lesson('u4b', 'Rhythms and Listening', 'الأناشيد والاستماع', (30, 31), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(27), WB(28)), learn=[
            chant('I Love the Mountains', ['I love the mountains,', 'I love the rolling hills,', 'I love the flowers,', 'I love the daffodils,', 'I love the campfire when all the stars are out.', 'I sit and look, I look and smile,', "I'm happy to be under this sky."], page=30, h='Chant and march.', ar='أنشدْ وسِرْ مع الإيقاع'),
            chant('Months and Seasons Chant', ["Back to school, it's fall.", 'September, October, November.', "Getting cooler, winter's here.", 'December, January, February.', "Flowers are out, it's spring.", 'March, April, May.', "Yummy, summer's here.", 'June, July, August,', 'And back again.'], page=31, h='Listen and match. Then chant and do.', ar='أنشودةُ الشهورِ والفصول'),
            words([['mountains', '⛰️', 'جبال'], ['cats', '🐈', 'قطط'], ['faces', '😀', 'وجوه'], ['ducks', '🦆', 'بطّ'], ['flowers', '🌸', 'زهور'], ['hills', '🏞️', 'تلال'], ['dresses', '👗', 'فساتين'], ['snakes', '🐍', 'أفاعٍ'], ['noses', '👃', 'أنوف']], page=30, h='Sounds and Letters: /z/, /s/, /iz/', ar='نطقُ s الجمع'),
        ], practice=[
            sort(['/z/ mountains', '/s/ cats', '/iz/ faces'], [['mountains', 0], ['flowers', 0], ['hills', 0], ['cats', 1], ['ducks', 1], ['snakes', 1], ['faces', 2], ['dresses', 2], ['noses', 2]], page=30, h='Listen, say, and number. Then read.', ar='صنِّفْ حسبَ نطقِ s في آخرِ الكلمة'),
            sort(['fall', 'winter', 'spring', 'summer'], [['September', 0], ['October', 0], ['November', 0], ['December', 1], ['January', 1], ['February', 1], ['March', 2], ['April', 2], ['May', 2], ['June', 3], ['July', 3], ['August', 3]], page=31, h='Name seasons and months.', ar='صنِّفِ الشهورَ في فصولها'),
            check([['chant the I Love the Mountains chant.', 'أنشدُ الأنشودة'], ['name seasons and months.', 'أذكرُ الفصولَ والشهور']], page=31),
        ]),
        lesson('u4c', 'Words in Action: Opposites', 'الكلمات: الأضداد', (32, 33), unit_t=ut, badge='↔️', cast=CAST, wbp=(WB(29), WB(30)), learn=[
            words([['long', '🐍', 'طويل'], ['short', '🐛', 'قصير'], ['big', '🐘', 'كبير'], ['small', '🐭', 'صغير'], ['quiet', '🤫', 'هادئ'], ['noisy', '📢', 'مزعج'], ['weak', '😩', 'ضعيف'], ['strong', '💪', 'قوي']], page=32, h='Listen, point, and say.', ar='استمعْ وأشِرْ وقُل'),
            dialog([['B1', 'What is it?'], ['B2', "It's big! It's gray."], ['B3', "It's a mouse!"], ['B2', "No, it's an elephant. A mouse is small."]], page=33, h='Guess what it is.', ar='خمِّنْ ما هو'),
        ], practice=[
            match(['long', 'big', 'quiet', 'weak'], ['short', 'small', 'noisy', 'strong'], page=32, h='Shout the opposites in two groups.', ar='صِلِ الكلمةَ بضدّها'),
            check([['act out one pair of opposites.', 'أمثّلُ زوجًا من الأضداد'], ['describe and guess what or who.', 'أصفُ وأخمّن']], page=33),
        ]),
        lesson('u4d', 'Phonics: C and G', 'الأصوات: C و G', (34, 35), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(31), WB(32)), learn=[
            abc([['c', 'cat', '🐈'], ['c', 'cake', '🎂'], ['c', 'cap', '🧢'], ['g', 'goat', '🐐'], ['g', 'gorilla', '🦍'], ['g', 'girl', '👧']], page=34, jingle=['C says /c/, /c/, cat.', 'C says /c/, /c/, cake.', 'C says /c/, /c/, cap.', 'G says /g/, /g/, goat.', 'G says /g/, /g/, gorilla.', 'G says /g/, /g/, girl.'], jingleT='C and G Jingles', h='Listen, read, and say.', ar='استمعْ واقرأْ وقُل'),
            words([['class', '🏫', 'فصل'], ['crab', '🦀', 'سرطان البحر'], ['glass', '🥛', 'كأس'], ['grass', '🌱', 'عشب']], page=34, h='Sounds and Letters: gr, cr, gl, cl', ar='الأصوات والحروف'),
            fun('Word Making Game', ['b, b', 'a, a', 'g, g', 'bag, bag', 'We got it!'], page=35, h='Listen to the teacher and hold up the letters.', ar='لعبةُ تكوينِ الكلمات'),
            advice('Nature is your home; look after it.', 'الطبيعةُ بيتُك؛ فاعتنِ بها', page=35),
        ], practice=[
            blank([['', 'ass', 'cl', ['cl', 'cr', 'gl', 'gr'], '🏫', 'class'], ['', 'ab', 'cr', ['cr', 'cl', 'gr', 'gl'], '🦀', 'crab'], ['', 'ass', 'gl', ['gl', 'gr', 'cl', 'cr'], '🥛', 'glass'], ['', 'ass', 'gr', ['gr', 'gl', 'cr', 'cl'], '🌱', 'grass']], page=34, h='Write gr, cr, gl, or cl.', ar='اكتبْ gr أو cr أو gl أو cl'),
            spell([['bag', '👜'], ['cat', '🐈'], ['goat', '🐐']], h='Word Making Game: spell the word.', ar='كوِّنِ الكلمة'),
            check([['tell if the words start with c or g.', 'أميّزُ c من g'], ['say two words that begin with c and two words that begin with g.', 'أقولُ كلماتٍ تبدأُ بـ c وبـ g']], page=35),
        ]),
    ]

def U5():
    ut = 'Unit 5 · Friends, Actions, Things'
    return [
        lesson('u5a', 'Talk Time', 'المحادثة', (36, 37), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(33), WB(34)), learn=[
            dialog([['Ali', 'Hello, Hashim.'], ['Hashim', "Good morning Ali. Where's Jake?"], ['Ali', "He can't come. He's helping his brother."], ['Ali', 'This is my friend, Omar.'], ['Hashim', 'Nice to meet you Omar!'], ['Omar', 'Nice to meet you, too!'], ['Ali', "Ready? Let's go to the new computer store!"]], page=36, h='Listen and say.', ar='استمعْ وقُل'),
            chant('"Good morning!" Chant', ["It's morning. Good morning! Good morning to you!", 'Good morning! Good morning to you!', 'How are you? How are you?', "It's so nice to see you.", "It's afternoon. Good afternoon!", 'Good afternoon to you!', "Here's homework, more homework for you!", "It's evening. Good evening! Good evening to you!", "It's playtime and bath time and bedtime for you!", 'Goodnight! Goodnight! Goodnight to you!'], page=37, h='Listen and chant.', ar='استمعْ وأنشِد'),
        ], practice=[
            mcq([["___! Let's go to school!", ['Good morning', 'Goodnight', 'Good evening'], 0], ["___! Let's have lunch!", ['Good afternoon', 'Goodnight', 'Good morning'], 0], ["___! Let's watch TV!", ['Good evening', 'Good morning', 'Good afternoon'], 0], ["___! Let's go to bed!", ['Goodnight', 'Good morning', 'Good afternoon'], 0]], nosay=True, page=37, h='Write.', ar='اخترِ التحيّةَ المناسبةَ للوقت'),
            check([['introduce someone, say "This is my friend … ." and "Let\'s …!"', 'أعرّفُ بصديقي وأقترح'], ['chant, tell the time of day and use greetings correctly.', 'أستخدمُ تحيّاتِ أوقاتِ اليومِ بشكلٍ صحيح']], page=37),
        ]),
        lesson('u5b', 'Rhythms and Listening', 'الأناشيد والاستماع', (38, 39), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(35), WB(36)), learn=[
            chant("We're playing, we're cycling", ["We're playing, we're cycling", 'Our friends are here and laughing', "They're jumping; they're cycling", 'As happy as can be!', "There's Omar, he's walking", 'His friend, Ali, is talking', "He's laughing; he's not cycling", 'As happy as can be!', 'Are you playing? Are they cycling?', "We're not playing; they're not cycling", "We're talking; we're walking", 'As happy as can be!'], page=38, h='Listen and chant.', ar='استمعْ وأنشِد'),
            advice('Help a friend in need.', 'ساعدْ صديقَك المحتاج', page=38),
            grammar(["He's / She's playing", "We're / You're / They're playing", "He's not / She's not cycling", "We're not / You're not / They're not playing"], page=39),
            dialog([['B1', 'Where is he?'], ['B2', "He's at home."], ['B1', 'Is he sitting?'], ['B2', 'Yes, he is.'], ['B1', 'Is he playing?'], ['B2', "No, he isn't."], ['B1', 'Is he watching TV?'], ['B2', "Yes, he is. Now it's my turn!"]], page=39, h='Choose a place. Ask and answer.', ar='اخترْ مكانًا ثم اسألْ وأجب'),
        ], practice=[
            mcq([['Omar ___ walking.', ['is', 'are', 'am'], 0], ['We ___ talking.', ['are', 'is', 'am'], 0], ["They're not ___.", ['cycling', 'cycle', 'cycles'], 0]], nosay=True, h='Choose.', ar='اختر'),
            check([['talk about what "I\'m, he/she\'s, we/you/they\'re" doing or not doing.', 'أتحدّثُ عمّا يفعلُه الآخرون'], ['ask and answer Yes / No questions about what people are doing.', 'أسألُ وأجيبُ بنعم أو لا']], page=39),
        ]),
        lesson('u5c', 'Words in Action: Food', 'الكلمات: الطعام', (40, 41), unit_t=ut, badge='🍋', cast=CAST, wbp=(WB(37), WB(38)), learn=[
            chant('Lemons are sour', ['Lemons are sour,', 'Apples are sweet!', 'Lemons are sour,', 'Cherries are sweet!', "They're not sour.", 'My soup is hot!', 'Ice-cream is cold,', 'Rice is hot,', "It's not cold.", 'Chips are salty,', "And they're tasty!", "Let's eat!"], page=40, h='Point and chant.', ar='أشِرْ وأنشِد'),
            words([['sour', '🍋', 'حامض'], ['sweet', '🍬', 'حلو'], ['hot', '🍲', 'ساخن'], ['cold', '🍦', 'بارد'], ['salty', '🧂', 'مالح'], ['tasty', '😋', 'لذيذ']], page=40, h='Words', ar='كلمات'),
            dialog([['B1', 'Is it cold or hot?'], ['B2', "It's cold. It's a fruit."], ['B1', 'What color is it?'], ['B2', "It's yellow."], ['B1', 'Is it sweet or sour?'], ['B2', "It's sour."], ['B1', "I know! It's a lemon!"], ['B2', "That's right! Do you want one?"], ['B1', "No, thanks. I don't like lemons. I like oranges."]], page=41, h='The 3 Questions Game: Ask and answer.', ar='لعبةُ الأسئلةِ الثلاثة'),
        ], practice=[
            match(['Lemons are', 'Apples are', 'Ice-cream is', 'Chips are'], ['sour.', 'sweet!', 'cold.', 'salty.'], page=40, h='Match.', ar='صِل'),
            check([['talk about food using the words "hot, cold, sour, sweet, salty, tasty"', 'أصفُ الطعام'], ['ask questions with "or", "want", and say what I like and what I don\'t like.', 'أسألُ وأعبّرُ عمّا أحبُّ وما لا أحب']], page=41),
        ]),
        lesson('u5d', 'Phonics: -s Sounds and Have', 'الأصوات: نطق s والفعل have', (42, 43), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(39), WB(40)), learn=[
            dialog([['G1', 'Do you have apples?'], ['G2', "No, I don't."], ['G1', 'Do you have sandwiches?'], ['G2', 'Yes, I do.'], ['G1', 'Do you have orange juice?'], ['G2', 'Yes, I do.']], page=42, h="What's in your bag? Listen, point, and say.", ar='ماذا في حقيبتِك؟'),
            words([['apples', '🍎', 'تفاح'], ['sandwiches', '🥪', 'شطائر'], ['orange juice', '🧃', 'عصير برتقال'], ['carrots', '🥕', 'جزر'], ['books', '📚', 'كتب'], ['notebooks', '📓', 'دفاتر'], ['a poster', '🖼️', 'ملصق'], ['pens', '🖊️', 'أقلام']], page=42, h='Ask your friend. Check YES or NO.', ar='اسألْ زميلك'),
            chant('', ['She has sandwiches and orange juice.', "She has orange juice but she doesn't have apples."], page=42, h='Say and write. Use and or but.', ar='استخدمْ and أو but'),
            dialog([['G1', 'Whose hat is that?'], ['G2', "Maybe it's Noura's."], ['G1', "Let's ask her!"]], page=43, h='Whose ... is that? Listen, point, and say.', ar='لِمَن هذا؟'),
        ], practice=[
            sort(['/s/', '/z/', '/iz/'], [['books', 0], ['carrots', 0], ['notebooks', 0], ['apples', 1], ['pens', 1], ['sandwiches', 2]], page=42, h='Listen and check. Say: /s/, /z/, /iz/', ar='صنِّفْ حسبَ نطقِ s'),
            mcq([['Do you have apples?', ["No, I don't.", 'No, I do.', "Yes, I don't."], 0], ['She has orange juice ___ she doesn\'t have apples.', ['but', 'and'], 0]], h='Choose.', ar='اختر'),
            check([['make the sounds for –s, ask and answer with "have", and use "and" or "but".', 'أنطقُ s وأستخدمُ have وand وbut'], ["ask and say whose something is using (name)'s.", "أقولُ لِمَن الشيءُ باستخدامِ 's"]], page=43),
        ]),
    ]

def INTRO():
    return [lesson('intro', 'Introduction: Classroom English', 'لغة الفصل', (2, 3), badge='🏫', cast=CAST, learn=[
        dialog([['T', 'Good morning. Welcome to class.'], ['T', "Let's play a game."], ['Ss', 'Good idea!'], ['T', 'Watch me.'], ['T', 'Make pairs.'], ['T', "Let's start!"], ['T', 'Okay! Stop!']], page=2, h='Listen and point.', ar='استمعْ وأشِر'),
        dialog([['T', 'Are you ready?'], ['Ss', 'Okay.'], ['T', "Let's do it again."], ['T', 'One more time.'], ['T', 'Wow! Good job!'], ['T', "Let's finish."], ['T', 'Please listen to me.'], ['T', 'You were great!'], ['T', 'Good-bye.']], page=3, h='Listen and point.', ar='استمعْ وأشِر'),
        words([['Good morning.', '🌅', 'صباح الخير'], ["Let's play a game.", '🎲', 'لنلعبْ لعبة'], ['Good idea!', '💡', 'فكرة جيدة'], ['Watch me.', '👀', 'انظروا إليّ'], ['Make pairs.', '👫', 'كوّنوا أزواجًا'], ["Let's start!", '🚀', 'لنبدأ'], ['Okay! Stop!', '✋', 'حسنًا! توقّفوا'], ['Are you ready?', '❓', 'هل أنتم مستعدّون؟'], ["Let's do it again.", '🔁', 'لنكرّرْها'], ['One more time.', '☝️', 'مرّةً أخرى'], ['Wow! Good job!', '👍', 'رائع! أحسنتم'], ["Let's finish.", '🏁', 'لننتهِ'], ['Please listen to me.', '👂', 'استمعوا إليّ من فضلكم'], ['You were great!', '🌟', 'كنتم رائعين'], ['Good-bye.', '👋', 'مع السلامة']], page=2, v='T', h='Classroom English', ar='لغةُ الفصل'),
    ])]

def PHONICS():
    K = [['a', 'apple', '🍎'], ['b', 'bear', '🐻'], ['c', 'cow', '🐄'], ['d', 'duck', '🦆'], ['e', 'egg', '🥚'], ['f', 'fish', '🐟'], ['g', 'goat', '🐐'], ['h', 'hat', '👒'], ['i', 'ink', '🖋️'],
         ['j', 'jet', '✈️'], ['k', 'kiwi', '🥝'], ['l', 'lion', '🦁'], ['m', 'monkey', '🐒'], ['n', 'nest', '🪺'], ['o', 'octopus', '🐙'], ['p', 'parrot', '🦜'], ['q', 'quilt', '🛏️'], ['r', 'rabbit', '🐇'],
         ['s', 'sun', '☀️'], ['t', 'tiger', '🐯'], ['u', 'umbrella', '☂️'], ['v', 'vase', '🏺'], ['w', 'wolf', '🐺'], ['x', 'fox', '🦊'], ['y', 'yard', '🏡'], ['z', 'zebra', '🦓']]
    return [
        lesson('ph', 'Phonics Practice: Phonics Jingle', 'تدريبات الأصوات: أنشودة الحروف', (44, 45), badge='🔤', cast=CAST, learn=[
            abc([[L.upper(), w, p] for L, w, p in K], page=44, h='Listen and chant. Listen and point to the letters, then the pictures.', ar='استمعْ إلى اسمِ كلِّ حرفٍ وصوتِه وكلمتِه', jingle=[f'{L.upper()} says /{L}/, /{L}/, {w}.' for L, w, p in K], jingleT='Phonics Jingle'),
        ], practice=[
            spell([['bear', '🐻'], ['duck', '🦆'], ['goat', '🐐'], ['kiwi', '🥝'], ['monkey', '🐒'], ['parrot', '🦜'], ['rabbit', '🐇'], ['tiger', '🐯'], ['zebra', '🦓']], page=45, h='Unscramble the letters and write the words.', ar='رتِّبِ الحروفَ لتكتبَ الكلمة'),
        ]),
        lesson('ph2', 'Handwriting Practice: Key Words', 'تدريب الخط: الكلمات المفتاحية', (46, 49), badge='✍️', cast=CAST, auto=False, learn=[
            trace('apple bear cow', page=46), trace('duck egg fish', page=46), trace('goat hat ink', page=47), trace('kiwi lion monkey', page=47), trace('nest octopus parrot', page=48), trace('rabbit sun tiger', page=48), trace('umbrella vase wolf', page=49), trace('fox yard zebra', page=49),
        ]),
        lesson('ph3', 'Words with a e i o u', 'كلمات بأصوات a e i o u', (50, 51), badge='🔡', cast=CAST, learn=[
            chant('We call it …', ["We call it 'a', but say apple.", "We call it 'a', so we say apron.", "We call it 'e', but we say elephant.", "We call it 'e', so we say eleven.", "We call it 'i', but we say ink.", "We call it 'i', so we say ice cream.", "We call it 'o', but we say orange.", "We call it 'o', so we say open.", "We call it 'u', but we say umbrella.", "We call it 'u', so we say uniform.", 'We call them sounds and letters!'], page=50, h='Listen, point, and say.', ar='الصوتُ القصيرُ والطويلُ للحروفِ المتحرّكة'),
            abc([['a', 'apple', '🍎', '/a/'], ['a', 'apron', '🥼', '/a_e/'], ['e', 'elephant', '🐘', '/e/'], ['e', 'eleven', 't:11', '/e_e/'], ['i', 'ink', '🖋️', '/i/'], ['i', 'ice cream', '🍦', '/i_e/'], ['o', 'orange', '🍊', '/o/'], ['o', 'open', '📖', '/o_e/'], ['u', 'umbrella', '☂️', '/u/'], ['u', 'uniform', '👔', '/u_e/']], page=50, h='Short and long vowels', ar='الحروفُ المتحرّكة'),
            words([['tap', '🚰', 'صنبور'], ['tape', '📼', 'شريط'], ['Tim', '👦', 'تيم'], ['time', '⏰', 'وقت'], ['snake', '🐍', 'أفعى'], ['cake', '🎂', 'كعكة'], ['line', '➖', 'خط'], ['Nile', '🏞️', 'نهر النيل']], page=51, h='Words with a_e, i_e — Long Vowels', ar='كلماتٌ بحروفٍ متحرّكةٍ طويلة'),
        ], practice=[
            mcq([['Look at the picture 🐍 and circle the right word.', ['snake', 'snak', 'sack', 'shake'], 0], ['Look at the picture 🎂 and circle the right word.', ['cake', 'Kate', 'cate', 'kake'], 0], ['Look at the picture 📼 and circle the right word.', ['tape', 'tap', 'pat', 'pate'], 0], ['Look at the picture ➖ and circle the right word.', ['line', 'nil', 'Nile', 'Lyn'], 0]], nosay=True, page=51, h='Look at the picture and circle the right word. Then listen and check.', ar='انظرْ إلى الصورةِ واخترِ الكلمةَ الصحيحة'),
            missing([['orange', 1, '🍊'], ['elephant', 1, '🐘'], ['ink', 1, '🖋️'], ['umbrella', 1, '☂️']], page=50, pool=list('aeiou'), h='Listen and write the letter a, e, i, o, or u.', ar='استمعْ واكتبِ الحرفَ المتحرّك'),
        ]),
    ]

UNITS = [
    dict(n=0, t='Introduction: Classroom English', ar='المقدّمة: لغةُ الفصل', c='#5a6270', p=[2, 3], items=INTRO()),
    dict(n=1, t='Feelings', ar='المشاعر', c='#e0592a', p=[4, 11], items=U1()),
    dict(n=2, t='Things We Wear', ar='ما نلبسُه', c='#1f7ae0', p=[12, 19], items=U2()),
    dict(n=3, t='Things We Do', ar='ما نفعلُه', c='#2f8f4a', p=[20, 27], items=U3()),
    dict(n=4, t='Beautiful Nature', ar='الطبيعةُ الجميلة', c='#8a3ab8', p=[28, 35], items=U4()),
    dict(n=5, t='Friends, Actions, Things', ar='أصدقاءُ وأفعالٌ وأشياء', c='#c8102e', p=[36, 43], items=U5()),
    dict(n=0, t='Phonics Practice', ar='تدريباتُ الأصوات', c='#d6457a', p=[44, 51], items=PHONICS()),
]
TOC_EXTRA = [
    {'t': 'مراجع الكتاب', 'items': [['Picture Dictionary — القاموس المصوّر', 52], ['Audio Track Lists', 56]]},
    {'t': 'Workbook — كتاب التمارين', 'items': [['Unit 1: Feelings', 64], ['Unit 2: Things We Wear', 72], ['Unit 3: Things We Do', 80], ['Unit 4: Beautiful Nature', 88], ['Unit 5: Friends, Actions, Things', 96]]},
]
