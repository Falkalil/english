"""We Can! Student's Book 1 — Part 1 (الصف الأول الابتدائي – الفصل الدراسي الأول).
كل النصوص الإنجليزية منقولة من صفحات الكتاب. أرقام الصفحات هي المطبوعة في الكتاب (صفحة PDF = المطبوعة + 6)."""
from dsl import *

META = dict(
    title='We Can! 1 – الإنجليزي – الصف الأول – الفصل الأول', short='We Can! 1',
    sub='الصفّ الأوّل الابتدائيّ · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='الصفّ الأوّل الابتدائيّ · الفصل الأوّل',
    label='إنجليزي الأول', name="We Can! 1", badge='1', off=6, abcId='ph',
    intro='استمعْ إلى كلِّ جملةٍ بصوتِ شخصيّتِها، وتعلّمِ الكلماتِ والحروفَ وأصواتَها، ثم تدرّبْ والعبْ. كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['hello', 'red', 'cow', 'triangle', 'Grandma', 'nose'], creditTop=69, creditColor='#c0392b')

# الشخصيّات وأصواتُها: [الاسم، اللون، الصوت، الرمز]
CAST = {
    'T': ['Teacher', '#2a6f97', 'T', '👨‍🏫'], 'Lb': ['Labeeb', '#2f8f4a', 'Lb', '🐨'], 'La': ['Labeeba', '#d6457a', 'La', '🐨'],
    'B1': ['Boy', '#1a74b8', 'b1', '👦'], 'B2': ['Jack', '#7a4ad8', 'b2', '👦'], 'B3': ['Boy', '#c0571a', 'b3', '🧒'],
    'G1': ['Girl', '#e07a1a', 'g1', '👧'], 'G2': ['Girl', '#e0592a', 'g2', '👧'], 'G3': ['Girl', '#2a9d8f', 'g3', '👧'], 'G4': ['Girl', '#8a3ab8', 'g4', '👧'],
}
WB = lambda goal: 62 + goal  # صفحة كتاب التمارين المطبوعة لكلِّ هدف

COLORS = [['red', '#e53935', 'أحمر'], ['orange', '#fb8c00', 'برتقالي'], ['yellow', '#fdd835', 'أصفر'], ['green', '#43a047', 'أخضر'], ['blue', '#1e88e5', 'أزرق'],
          ['purple', '#8e24aa', 'بنفسجي'], ['pink', '#f48fb1', 'وردي'], ['white', '#ffffff', 'أبيض'], ['black', '#212121', 'أسود'], ['brown', '#795548', 'بنّي']]
KEYW = {'a': ['apple', '🍎'], 'b': ['bear', '🐻'], 'c': ['cow', '🐄'], 'd': ['duck', '🦆'], 'e': ['egg', '🥚'], 'f': ['fish', '🐟'], 'g': ['goat', '🐐'], 'h': ['hat', '👒'],
        'i': ['ink', '🖋️'], 'j': ['jet', '✈️'], 'k': ['kiwi', '🥝'], 'l': ['lion', '🦁'], 'm': ['monkey', '🐒'], 'n': ['nest', '🪺'], 'o': ['octopus', '🐙'], 'p': ['pen', '🖊️'],
        'q': ['quilt', '🛏️'], 'r': ['rabbit', '🐇'], 's': ['sun', '☀️'], 't': ['tiger', '🐯'], 'u': ['umbrella', '☂️'], 'v': ['vase', '🏺'], 'w': ['wolf', '🐺'], 'x': ['fox', '🦊'],
        'y': ['yard', '🏡'], 'z': ['zebra', '🦓']}
def L(ch, word=True): k = KEYW[ch]; return [ch.upper(), k[0] if word else '', k[1] if word else '']

def U1():
    ut = 'Unit 1 · My Friends'
    return [
        lesson('u1a', 'Talk Time', 'المحادثة', (4, 5), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(1), WB(2)), learn=[
            dialog([['G1', 'Hello.'], ['La', 'Hi.'], ['G1', "What's your name?"], ['La', "My name's Labeeba."]], page=4, h='Listen and do.', ar='استمعْ وطبِّق'),
            dialog([['B1', "What's your name?"], ['Lb', "My name's Labeeb."]], page=4, h='Practice the talks in pairs.', ar='تدرّبْ على المحادثةِ مع زميلك'),
            grammar(["My name's = My name is"], page=5),
            fun('Greeting Game', ['Hello.', "What's your name?"], page=5, h='Quickly greet five people.', ar='حيِّ خمسةَ زملاءَ بسرعة'),
        ], practice=[
            blank([["My", "Labeeba.", "name's", ["name's", 'Hello', 'your']], ["What's your", '?', 'name', ['name', 'Hi', 'my']]], h='Complete.', ar='أكملِ الجملة'),
            trace('Hello.', page=WB(1)),
            check([['say "Hello", "What\'s your name?", and "My name\'s …".', 'أقولُ: Hello، وأسألُ عن الاسمِ وأجيب'], ['say "Hello" when I come to class.', 'أقولُ Hello عندما أدخلُ الفصل']], page=5),
        ]),
        lesson('u1b', 'Rhythms and Sounds', 'الأناشيد والأصوات', (6, 7), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(3), WB(4)), learn=[
            chant('Hello Chant', ['Hello, hello, hello.', 'How are you?', "I'm fine. I'm fine.", "I'm fine, thank you. And you?"], page=6),
            words([["I'm", '🙋', 'أنا'], ['fine', '😊', 'بخير'], ['thank you', '🙏', 'شكرًا لك']], page=6, h='Listen and pronounce.', ar='استمعْ وانطق'),
            chant('Good-bye Chant', ['Good-bye, good-bye.', 'Good-bye to you.', 'Good-bye, good-bye.', 'Oh, see you again.'], page=6),
            dialog([['B1', 'How are you?'], ['B3', "I'm fine, thank you."]], page=7, h='Greeting Relay: Pass the greeting down the line.', ar='سباقُ التحيّة: مرِّرِ التحيّةَ في الصفّ'),
            grammar(["I'm = I am"], page=7),
        ], practice=[
            listen([['How are you?', ["I'm fine, thank you.", "My name's Labeeb.", 'Good-bye.'], 0], ['Good-bye, good-bye.', ['Hello.', 'See you again.', 'Thank you.'], 1]], h='Listen and choose the answer.', ar='استمعْ واخترِ الردَّ المناسب'),
            check([['chant the Hello Chant or the Good-bye Chant.', 'أنشدُ نشيدَ التحيّةِ أو الوداع'], ['ask "How are you?" when I come to class.', 'أسألُ: How are you? عندما أدخلُ الفصل']], page=7),
        ]),
        lesson('u1c', 'Words: Colors', 'الكلمات: الألوان', (8, 9), unit_t=ut, badge='🎨', cast=CAST, wbp=(WB(5), WB(6)), learn=[
            words([[c, h, a] for c, h, a in COLORS], page=8, h="What's this color? Chant and point.", ar='ما هذا اللون؟ أنشدْ وأشِر'),
            chant('Rainbow Chant', ['Red and yellow and pink and blue,', 'Purple and orange and green.', 'I can see a rainbow,', 'See a rainbow,', 'See a rainbow now.'], page=8),
            fun('Color Race', ['Touch something … yellow.'], page=9, h='Listen and touch as fast as you can!', ar='استمعْ والمسْ شيئًا بهذا اللونِ بأسرعِ ما يمكن'),
            grammar(["what's = what is"], page=9),
        ], practice=[
            listen([[c, [h] + [x[1] for x in COLORS if x[0] != c][i % 3::3][:2], 0, 'w'] for i, (c, h, a) in enumerate(COLORS[:6])], pics=True, h='Listen and touch the color.', ar='استمعْ والمسِ اللون'),
            check([['say the names of five colors.', 'أذكرُ أسماءَ خمسةِ ألوان'], ['find three colors in the classroom.', 'أجدُ ثلاثةَ ألوانٍ في الفصل']], page=9),
        ]),
        lesson('u1d', 'Phonics: Alphabet Chant', 'الأصوات: أنشودة الحروف', (10, 11), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(7), WB(8)), learn=[
            chant('Alphabet Chant', ['A B C D E F G', 'H I J K L M N', 'O P Q', 'R S T', 'U V W X Y Z'], page=10, h='Chant and point.', ar='أنشدْ وأشِرْ إلى الحروف'),
            abc([L(c, False) for c in 'abcdefghijklmnopqrstuvwxyz'], page=10, h='Listen to the letter names.', ar='استمعْ إلى أسماءِ الحروف'),
            text('<p>اصنعْ بطاقةً باسمِك: اكتبِ اسمَك وارسمْ صورًا ثم اعرضْها على زملائك.</p>', h='Make a name card. Write your name, draw some pictures, and show your card.', ar='بطاقة الاسم', page=11),
            advice('Help your friends.', 'ساعدْ أصدقاءك', page=11),
        ], practice=[
            write(prompt="My name's …", ideas=["My name's"], model="My name's Labeeb.", page=11, h='Make a name card.', ar='اكتبِ اسمَك'),
            order([[['B', 'C', 'A', 'D'], 'A B C D'], [['G', 'E', 'F', 'H'], 'E F G H']], h='Put the letters in order.', ar='رتِّبِ الحروفَ أبجديًّا'),
            check([['chant the Alphabet Chant.', 'أنشدُ أنشودةَ الحروف'], ['make my name card.', 'أصنعُ بطاقةَ اسمي']], page=11),
        ]),
    ]

def U2():
    ut = 'Unit 2 · My Body'
    return [
        lesson('u2a', 'Talk Time', 'المحادثة', (12, 13), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(9), WB(10)), learn=[
            dialog([['B1', 'Close your eyes!'], ['Lb', 'Okay!'], ['B2', 'Open your eyes!'], ['Lb', 'Okay!'], ['B3', 'Raise your hands!'], ['Lb', 'Okay!'], ['B1', 'Clap your hands!'], ['Lb', 'Okay!']], page=12, h='Listen, shout, and do.', ar='استمعْ ورَدِّدْ بصوتٍ عالٍ ونفّذ'),
            words([['Close your eyes!', '😌', 'أغمضْ عينيك'], ['Open your eyes!', '👀', 'افتحْ عينيك'], ['Raise your hands!', '🙌', 'ارفعْ يديك'], ['Clap your hands!', '👏', 'صفّقْ بيديك']], page=12, v='n', h='Listen and do.', ar='استمعْ ونفّذ'),
            fun('Do It Quickly!', ['Raise your hands!', 'Close your eyes!', 'Open your eyes!', 'Clap your hands!'], page=13, h='Listen and try to keep up.', ar='استمعْ ونفّذْ بسرعة'),
        ], practice=[
            check([['listen to the teacher and do the body actions.', 'أستمعُ للمعلّمِ وأنفّذُ الحركات'], ['say "Close your eyes." or "Open your eyes." to a partner.', 'أقولُ لزميلي: أغمضْ / افتحْ عينيك']], page=13),
        ]),
        lesson('u2b', 'Rhythms and Sounds', 'الأناشيد والأصوات', (14, 15), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(11), WB(12)), learn=[
            chant('Head, Shoulders, Knees, and Toes', ['Head, shoulders, knees, and toes.', 'Knees and toes.', 'Head, shoulders, knees, and toes.', 'Knees and toes.', 'Eyes and ears and mouth and nose.', 'Head, shoulders, knees, and toes.', 'Knees and toes.'], page=14, h='Chant and point.', ar='أنشدْ وأشِرْ إلى أجزاءِ جسمِك'),
            words([['head', '🗣️', 'رأس'], ['shoulders', '🤷', 'كتفان'], ['knees', '🦵', 'ركبتان'], ['toes', '🦶', 'أصابع القدم'], ['eyes', '👀', 'عينان'], ['ears', '👂', 'أذنان'], ['mouth', '👄', 'فم'], ['nose', '👃', 'أنف']], page=14, h='Listen, point, and pronounce.', ar='استمعْ وأشِرْ وانطق'),
            grammar(['One: head, mouth, nose', 'More than One: shoulders, eyes, ears'], page=15),
            fun('The Teacher Says', ['Touch your nose!'], page=15, h='Touch what your teacher says.', ar='المسْ ما يقولُه المعلّم', v='T'),
            advice('Wash your hands.', 'اغسلْ يديك', page=15),
        ], practice=[
            sort(['One (واحد)', 'More than One (أكثر من واحد)'], [['head', 0], ['mouth', 0], ['nose', 0], ['shoulders', 1], ['eyes', 1], ['ears', 1]], page=15, h='Grammar Toolbox: One or more than one?', ar='صنِّفْ: مفردٌ أم أكثرُ من واحد'),
            check([['chant the Head, Shoulders, Knees, and Toes chant.', 'أنشدُ أنشودةَ الرأسِ والكتفين'], ['tell a friend to touch two body parts.', 'أطلبُ من زميلي لمسَ جزأينِ من جسمِه']], page=15),
        ]),
        lesson('u2c', 'Words: Classroom Actions', 'الكلمات: تعليمات الفصل', (16, 17), unit_t=ut, badge='🏫', cast=CAST, wbp=(WB(13), WB(14)), learn=[
            dialog([['T', 'Please stand up.'], ['T', 'Please come to the front.'], ['T', 'Please make a line.'], ['T', 'Please make a circle.'], ['T', 'Please go back to your seat.'], ['T', 'Please sit down.']], page=16, h='Listen and point.', ar='استمعْ وأشِر'),
            words([['Please stand up.', '🧍', 'قفْ من فضلك'], ['Please come to the front.', '➡️', 'تعالَ إلى الأمام'], ['Please make a line.', '🚶‍♂️', 'اصنعوا صفًّا'], ['Please make a circle.', '⭕', 'اصنعوا دائرة'], ['Please go back to your seat.', '🔙', 'عدْ إلى مقعدك'], ['Please sit down.', '🪑', 'اجلسْ من فضلك']], page=16, v='T', h='Listen again, say, and do.', ar='استمعْ مرّةً أخرى وقُلْ ونفّذ'),
            dialog([['B1', 'Please stand up!'], ['B2', 'Okay!'], ['B1', 'Please sit down!'], ['B2', 'Okay!']], page=17, h='Be the Teacher: Give instructions to your partner.', ar='كنْ أنت المعلّم'),
        ], practice=[
            check([['do three classroom actions.', 'أنفّذُ ثلاثَ تعليماتٍ صفّيّة'], ['give two classroom instructions to a friend.', 'أعطي زميلي تعليمتين']], page=17),
        ]),
        lesson('u2d', 'Phonics: Big and Small Letters', 'الأصوات: الحروف الكبيرة والصغيرة', (18, 19), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(15), WB(16)), learn=[
            chant('Alphabet Chant', ['Aa Bb Cc', 'Dd Ee Ff', 'Gg Hh Ii Jj Kk', 'Ll Mm Nn Oo Pp', 'Qq Rr Ss Tt Uu', 'Vv Ww Xx Yy Zz'], page=18, h='Chant and point at the big letters. Chant again and point at the small letters.', ar='أنشدْ وأشِرْ إلى الحروفِ الكبيرةِ ثم الصغيرة'),
            text('<div class="en" dir="ltr" style="font-size:22px;line-height:2"><b>Short letters:</b> a c e i m n o r s u v w x z<br><b>Tall letters:</b> b d f h k l<br><b>Tail letters:</b> g j p q y</div>', h='Short, Tall, and Tail Letters', ar='حروفٌ قصيرة، وطويلة، وذاتُ ذيل', page=19),
        ], practice=[
            sort(['Short letters', 'Tall letters', 'Tail letters'], [[c, 0] for c in 'acemo'] + [[c, 1] for c in 'bdhkl'] + [[c, 2] for c in 'gjpy'], page=19, h='Listen and do: short, tall, or tail?', ar='صنِّفِ الحروفَ: قصيرة، طويلة، ذاتُ ذيل'),
            match(['A', 'B', 'D', 'E', 'G', 'Q'], ['a', 'b', 'd', 'e', 'g', 'q'], h='Match the big and small letters.', ar='صِلِ الحرفَ الكبيرَ بالصغير'),
            order([[['z', 'y', 'x', 'w'], 'z y x w']], h='Say the alphabet from z to a: put the letters in order.', ar='رتِّبِ الحروفَ من z إلى a'),
            check([['point to and say all the small letters from a to z.', 'أشيرُ إلى الحروفِ الصغيرةِ من a إلى z وأقولُها'], ['point to and say the alphabet from z to a.', 'أقولُ الحروفَ من z إلى a']], page=19),
        ]),
    ]

def U3():
    ut = 'Unit 3 · My Family'
    return [
        lesson('u3a', 'Talk Time', 'المحادثة', (20, 21), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(17), WB(18)), learn=[
            dialog([['B1', 'This is my brother, Jack.'], ['Lb', 'Nice to meet you.'], ['B2', 'Nice to meet you, too.']], page=20, h='Listen and say.', ar='استمعْ وقُل'),
            dialog([['G2', 'This is my sister.'], ['G1', 'Nice to meet you.'], ['G3', 'Nice to meet you, too.']], page=20, h='Act out the talk in threes.', ar='مثِّلوا المحادثةَ في مجموعاتٍ ثلاثيّة'),
            dialog([['B1', 'This is my friend, Ted.'], ['B3', 'Nice to meet you.'], ['B2', 'Nice to meet you, too.']], page=21, h="Let's Shake Hands: Make threes. Introduce each other.", ar='لنتصافح: عرِّفْ زملاءَك ببعضهم'),
        ], practice=[
            mcq([['This is my brother, Jack.', ['Nice to meet you.', 'Okay!', 'Good-bye.'], 0], ['Nice to meet you.', ['Nice to meet you, too.', "I'm six years old.", 'Thank you.'], 0]], h='Choose the answer.', ar='اخترِ الردَّ المناسب'),
            check([['act out one of the talks about introducing my brother or sister.', 'أمثّلُ محادثةً أعرّفُ فيها بأخي أو أختي'], ['introduce one friend to another friend.', 'أعرّفُ صديقًا بصديقٍ آخر']], page=21),
        ]),
        lesson('u3b', 'Rhythms and Sounds', 'الأناشيد والأصوات', (22, 23), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(19), WB(20)), learn=[
            chant('Five Little Monkeys', ['Five little monkeys jumping on the bed.', 'One fell off and bumped his head. Ouch!', 'Mom called the doctor and the doctor said,', '"No more monkeys jumping on the bed!"'], page=22, h='Chant and do.', ar='أنشدْ ومثِّلِ الحركات'),
            words([['Mom', '👩', 'أمّي'], ['Dad', '👨', 'أبي'], ['Grandma', '👵', 'جدّتي'], ['Grandpa', '👴', 'جدّي']], page=22, h='Chant and change the names.', ar='أنشدْ وغيِّرِ الأسماء'),
            fun('Five Little Monkeys Game', ['No more monkeys jumping on the bed!'], page=23, h='Act out the chant.', ar='مثِّلِ الأنشودة'),
            advice('Obey your parents.', 'أطِعْ والديك', page=23),
        ], practice=[
            mcq([['How many little monkeys?', ['Five', 'Two', 'Ten'], 0], ['Who called the doctor?', ['Mom', 'Dad', 'Grandpa'], 0]], h='Read and choose.', ar='اقرأْ واختر'),
            check([['shout "No more monkeys jumping on the bed!"', 'أهتفُ بالجملة'], ['do the hand actions for the Five Little Monkeys chant.', 'أؤدّي حركاتِ اليدين في الأنشودة']], page=23),
        ]),
        lesson('u3c', 'Words: My Family', 'الكلمات: عائلتي', (24, 25), unit_t=ut, badge='👨‍👩‍👧', cast=CAST, wbp=(WB(21), WB(22)), learn=[
            words([['Grandpa', '👴', 'جدّ'], ['Grandma', '👵', 'جدّة'], ['Dad', '👨', 'أب'], ['Mom', '👩', 'أم'], ['brother', '👦', 'أخ'], ['sister', '👧', 'أخت']], page=24, h='Listen, point, and say.', ar='استمعْ وأشِرْ وقُل'),
            fun('Five Finger Game', ['Mom', 'Grandma', 'Dad', 'brother', 'sister', 'Grandpa'], page=25, h="Put down your fingers one by one. Don't move them!", ar='أنزلْ أصابعَك واحدًا تلوَ الآخر'),
        ], practice=[
            write(prompt='Draw a family. Show your drawing and say who they are.', ideas=['This is my Mom.', 'This is my Dad.', 'This is my brother.', 'This is my sister.'], page=24, h='Draw a family.', ar='ارسمْ عائلتَك وعرِّفْ بها'),
            check([['play the Five Finger Game.', 'ألعبُ لعبةَ الأصابعِ الخمسة'], ['show a family drawing and say who they are.', 'أعرضُ رسمَ عائلتي وأعرّفُ بأفرادها']], page=25),
        ]),
        lesson('u3d', 'Phonics: A to E', 'الأصوات: من A إلى E', (26, 27), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(23), WB(24)), learn=[
            abc([L(c) for c in 'abcde'], page=26, jingle=[f'{c.upper()} says /{c}/, /{c}/, {KEYW[c][0]}.' for c in 'abcde'], jingleT='A says /a/, /a/, apple…'),
            trace('A B C D E', page=26, h='Trace and copy.', ar='تتبّعْ وانسخ'),
            dialog([['G1', "What's this letter?"], ['G2', "It's an E!"], ['G1', "What's this letter?"], ['G3', "It's a C!"]], page=27, h='Guess the Letter: Write in the air and ask your partner.', ar='خمِّنِ الحرف'),
        ], practice=[
            missing([['APPLE', 1, '🍎'], ['BEAR', 1, '🐻'], ['COW', 1, '🐄'], ['DUCK', 1, '🦆'], ['EGG', 1, '🥚']], page=27, upper=True, pool=list('abcde'), h='Listen and write.', ar='استمعْ واكتبِ الحرفَ الناقص'),
            check([['make the sound of the letters A, B, C, D, and E.', 'أنطقُ أصواتَ الحروف A–E'], ['write the letters A to E in the air.', 'أكتبُ الحروفَ A–E في الهواء']], page=27),
        ]),
    ]

def U4():
    ut = 'Unit 4 · How Old Are You?'
    NUM = [['one', 't:1', 'واحد'], ['two', 't:2', 'اثنان'], ['three', 't:3', 'ثلاثة'], ['four', 't:4', 'أربعة'], ['five', 't:5', 'خمسة'], ['six', 't:6', 'ستة'], ['seven', 't:7', 'سبعة'], ['eight', 't:8', 'ثمانية'], ['nine', 't:9', 'تسعة'], ['ten', 't:10', 'عشرة']]
    return [
        lesson('u4a', 'Talk Time', 'المحادثة', (28, 29), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(25), WB(26)), learn=[
            dialog([['G1', 'How old are you?'], ['G2', "I'm six years old."], ['G3', "I'm seven years old."]], page=28, h='Listen and say.', ar='استمعْ وقُل'),
            fun('How Old Are You?', ['How old are you?', "I'm seven years old."], page=29, h='Quickly ask three people.', ar='اسألْ ثلاثةَ زملاءَ بسرعة'),
            grammar(["it's = it is"], page=29),
        ], practice=[
            blank([["I'm", 'years old.', 'six', ['six', 'name', 'fine']], ['How', 'are you?', 'old', ['old', 'name', 'this']]], h='Complete.', ar='أكمل'),
            check([['say my age.', 'أقولُ عمري'], ['ask someone "How old are you?" and get the answer.', 'أسألُ زميلي عن عمرِه وأحصلُ على الإجابة']], page=29),
        ]),
        lesson('u4b', 'Rhythms and Sounds', 'الأناشيد والأصوات', (30, 31), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(27), WB(28)), learn=[
            chant('Ten Little Camels', ['One little, two little, three little camels.', 'Four little, five little, six little camels.', 'Seven little, eight little, nine little camels.', 'Ten little camels here.'], page=30, h='Listen and chant.', ar='استمعْ وأنشِد'),
            words(NUM, page=30, h='Listen and say.', ar='استمعْ وقُلِ الأعداد'),
            dialog([['T', 'How many times did I clap?'], ['B1', 'I know! Five.']], page=31, h='Clap and Guess the Number', ar='صفّقْ وخمِّنِ العدد'),
        ], practice=[
            order([[['two', 'one', 'three'], 'one two three'], [['six', 'four', 'five'], 'four five six'], [['nine', 'seven', 'eight', 'ten'], 'seven eight nine ten']], h='Put the numbers in order.', ar='رتِّبِ الأعداد'),
            check([['chant the Ten Little Camels chant.', 'أنشدُ أنشودةَ الجمالِ العشرة'], ['play the Clap and Guess the Number Game.', 'ألعبُ لعبةَ التصفيقِ وتخمينِ العدد']], page=31),
        ]),
        lesson('u4c', 'Words: Shapes', 'الكلمات: الأشكال', (32, 33), unit_t=ut, badge='🔷', cast=CAST, wbp=(WB(29), WB(30)), learn=[
            words([['square', '🟦', 'مربّع'], ['triangle', '🔺', 'مثلّث'], ['rectangle', '▬', 'مستطيل'], ['circle', '⚪', 'دائرة'], ['diamond', '🔷', 'معيّن'], ['star', '⭐', 'نجمة']], page=32, h='Listen and point.', ar='استمعْ وأشِر'),
            dialog([['G1', "What's this shape?"], ['G2', "It's a triangle!"], ['G1', "That's right."]], page=33, h='Finger Shapes: Say the name of the shape your partner makes.', ar='أشكالُ الأصابع'),
            advice('Do your homework.', 'أدِّ واجبَك', page=33),
        ], practice=[
            check([['say the names of three shapes.', 'أذكرُ أسماءَ ثلاثةِ أشكال'], ['find three shapes outside of home.', 'أجدُ ثلاثةَ أشكالٍ خارجَ البيت']], page=33),
        ]),
        lesson('u4d', 'Phonics: F to J', 'الأصوات: من F إلى J', (34, 35), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(31), WB(32)), learn=[
            abc([L(c) for c in 'fghij'], page=34, jingle=[f'{c.upper()} says /{c}/, /{c}/, {KEYW[c][0]}.' for c in 'fghij'], jingleT='F says /f/, /f/, fish…'),
            trace('F G H I J', page=34, h='Trace and copy.', ar='تتبّعْ وانسخ'),
        ], practice=[
            missing([['FISH', 1, '🐟'], ['GOAT', 1, '🐐'], ['HAT', 1, '👒'], ['INK', 1, '🖋️'], ['JET', 1, '✈️']], page=35, upper=True, pool=list('fghij'), h='Listen and write.', ar='استمعْ واكتبِ الحرفَ الناقص'),
            check([['make the sounds of the letters F, G, H, I, and J.', 'أنطقُ أصواتَ الحروف F–J'], ['write the letters A to J at home.', 'أكتبُ الحروفَ A–J في البيت']], page=35),
        ]),
    ]

def U5():
    ut = "Unit 5 · What's This? What's That?"
    return [
        lesson('u5a', 'Talk Time', 'المحادثة', (36, 37), unit_t=ut, badge='🗣️', cast=CAST, wbp=(WB(33), WB(34)), learn=[
            dialog([['G1', "What's this?"], ['G2', "It's a pencil."], ['G3', "What's that?"], ['G4', "It's a notebook."]], page=36, h='Listen and say.', ar='استمعْ وقُل'),
            grammar(['This is an apple.', "That's a book."], page=37),
            words([['apple', '🍎', 'تفاحة'], ['book', '📕', 'كتاب'], ['pencil', '✏️', 'قلم رصاص'], ['notebook', '📓', 'دفتر'], ['pen', '🖊️', 'قلم'], ['eraser', '🧽', 'ممحاة'], ['orange', '🍊', 'برتقالة']], page=37, h='Trace. Then point and say.', ar='أشِرْ وقُل'),
        ], practice=[
            mcq([["___ is an apple. (near me)", ['This', 'That'], 0], ["___'s a book. (far from me)", ['That', 'This'], 0], ["It's ___ apple.", ['an', 'a'], 0], ["It's ___ pencil.", ['a', 'an'], 0]], nosay=True, h='Grammar Toolbox: This is … / That\'s a / an', ar='اخترِ الكلمةَ المناسبة'),
            check([['ask someone "What\'s this?", "What\'s that?" and get the answer.', 'أسألُ: ما هذا؟ ما ذلك؟ وأحصلُ على الإجابة'], ['point and say "This is an apple" and "That\'s a book."', 'أشيرُ وأقول']], page=37),
        ]),
        lesson('u5b', 'Rhythms and Sounds', 'الأناشيد والأصوات', (38, 39), unit_t=ut, badge='🎵', cast=CAST, wbp=(WB(35), WB(36)), learn=[
            chant('How Old Are They?', ['How old are you? How old are you?', 'I am ten, I am ten.', 'How old is Abdullah? How old is Abdullah?', 'He is ten. He is ten.', 'How old is she? How old is she?', 'Who is she? Who is she?', 'How old is Amina? How old is Amina?', 'She is ten. She is ten.', 'How old are you? How old are you?', 'We are ten. We are ten.', 'We are, they are. We are, they are.'], page=38, h='Listen and chant.', ar='استمعْ وأنشِد'),
            dialog([['G1', 'How old are you?'], ['G2', "We're ten."]], page=39, h='Ask and answer.', ar='اسألْ وأجب'),
        ], practice=[
            mcq([['How old is Abdullah?', ['He is ten.', 'She is ten.', 'We are ten.'], 0], ['How old is Amina?', ['She is ten.', 'He is ten.', 'I am ten.'], 0], ['How old are you? (you and your friend)', ['We are ten.', 'He is ten.', 'She is ten.'], 0]], h='Choose the answer.', ar='اخترِ الإجابة'),
            check([['ask "How old is he / she?" and get the answer.', 'أسألُ عن عمرِه / عمرِها'], ['ask "How old are we / you / they?" and get the answer.', 'أسألُ عن أعمارِ مجموعة']], page=39),
        ]),
        lesson('u5c', 'Words: What Color Is It?', 'الكلمات: ما لونه؟', (40, 41), unit_t=ut, badge='🎨', cast=CAST, wbp=(WB(37), WB(38)), learn=[
            chant('What Color Is It?', ['What color is it? What color is it?', 'Is it purple? Is it pink?', 'Is it red? Is it green?', "It's not purple. It's not pink.", "It's not red. It's not green.", "It's black and white.", "It's a cow. Is that right?", "Yes, it is. You're right!", '', 'What color are they? What color are they?', 'Are they yellow? Are they blue?', 'Are they orange? Are they white?', "They're yellow and orange and blue and white…", "They're parrots! Am I right?", "Yes, you are. You're right!"], page=40, h='Chant and point.', ar='أنشدْ وأشِر'),
            words([['cow', '🐄', 'بقرة'], ['parrots', '🦜', 'ببغاوات']], page=40),
            dialog([['G1', 'What color is it?'], ['G2', 'Is it red?'], ['G1', "It's not red. It's black and white."], ['G2', "It's a cow!"], ['G1', "Yes, it is. You're right!"]], page=41, h='Ask and answer. Guess.', ar='اسألْ وأجبْ وخمِّن'),
        ], practice=[
            mcq([['What color is the cow?', ['black and white', 'red and green', 'purple and pink'], 0], ['Are they parrots?', ["Yes, you are. You're right!", "It's not red."], 0]], h='Choose the answer.', ar='اختر'),
            check([['ask "What color is it?", "Is it red?" and get the answer.', 'أسألُ عن لونِ شيءٍ وأحصلُ على الإجابة'], ['ask "What color are they?", "Are they black?" and get the answer.', 'أسألُ عن لونِ أشياءَ وأحصلُ على الإجابة']], page=41),
        ]),
        lesson('u5d', 'Phonics: A to J', 'الأصوات: مراجعة A–J', (42, 43), unit_t=ut, badge='🔤', cast=CAST, wbp=(WB(39), WB(40)), learn=[
            abc([L(c) for c in 'abcdefghij'], page=42, h='Listen and say.', ar='استمعْ وقُل', jingle=[f'{c.upper()} says /{c}/, /{c}/, {KEYW[c][0]}.' for c in 'abcdefghij']),
            advice('Keep your school things tidy.', 'حافظْ على أدواتِك المدرسيّةِ مرتّبة', page=42),
        ], practice=[
            missing([['FISH', 1, '🐟'], ['INK', 1, '🖋️'], ['COW', 1, '🐄'], ['HAT', 1, '👒'], ['GOAT', 1, '🐐'], ['APPLE', 1, '🍎'], ['JET', 1, '✈️'], ['BEAR', 1, '🐻'], ['DUCK', 1, '🦆'], ['EGG', 1, '🥚']], page=42, upper=True, pool=list('abcdefghij'), h='Listen and say. Write the first letter.', ar='استمعْ واكتبِ الحرفَ الأوّل'),
            check([['make the sounds of the letters A, B, C, D, E, F, G, H, I, J.', 'أنطقُ أصواتَ الحروف A–J'], ['write the letters A to J.', 'أكتبُ الحروف A–J']], page=43),
        ]),
    ]

def INTRO():
    return [lesson('intro', 'Introduction: Classroom English', 'لغة الفصل', (2, 3), badge='🏫', cast=CAST, wbp=(61, 62), learn=[
        dialog([['T', 'Welcome!'], ['T', 'Put your bags away.'], ['T', 'Take out your pencils.'], ['T', 'Take out your books.'], ['T', 'Please take a seat.'], ['T', 'Please open the window.'], ['B1', 'Okay.'], ['T', 'Thank you.'], ['B1', "You're welcome."]], page=2, h='Listen and point.', ar='استمعْ وأشِر'),
        words([['Welcome!', '👋', 'أهلًا وسهلًا'], ['Put your bags away.', '🎒', 'ضعوا حقائبَكم جانبًا'], ['Take out your pencils.', '✏️', 'أخرجوا أقلامَكم'], ['Take out your books.', '📚', 'أخرجوا كتبَكم'], ['Please take a seat.', '🪑', 'تفضّلْ بالجلوس'], ['Please open the window.', '🪟', 'افتحِ النافذةَ من فضلك'], ['Okay.', '👌', 'حسنًا'], ['Thank you.', '🙏', 'شكرًا'], ["You're welcome.", '😊', 'عفوًا']], page=2, v='T', h='Listen and do.', ar='استمعْ ونفّذ'),
    ], practice=[
        mcq([['Thank you.', ["You're welcome.", 'Welcome!', 'Okay.'], 0], ['Please open the window.', ['Okay.', 'Thank you.', 'Hello.'], 0]], h='Choose the answer.', ar='اخترِ الردَّ المناسب'),
    ])]

def PHONICS():
    al = 'abcdefghijklmnopqrstuvwxyz'
    return [
        lesson('ph', 'Phonics Practice: Alphabet Jingle', 'تدريبات الأصوات: أنشودة الحروف', (44, 45), badge='🔤', cast=CAST, learn=[
            abc([L(c) for c in al], page=44, h='Listen and say. Point and say. Say the key words.', ar='استمعْ إلى اسمِ كلِّ حرفٍ وصوتِه وكلمتِه المفتاحيّة', jingle=[f'{c.upper()} says /{c}/, /{c}/, {KEYW[c][0]}.' for c in al], jingleT='Alphabet Jingle'),
            text('<p>Activity 1: Listen and touch the words. Use all ten fingers!<br>Activity 2: Cover five words. Listen and play Word-finder.</p>', h='Phonics Practice', ar='المسِ الكلماتِ عندَ سماعها', page=45),
        ], practice=[
            missing([[KEYW[c][0], 1, KEYW[c][1]] for c in 'klmnopqrst'], page=48, pool=list('klmnopqrst'), h='Trace and write: the first letter.', ar='اخترِ الحرفَ الأوّلَ للكلمة'),
            missing([[KEYW[c][0], 1, KEYW[c][1]] for c in 'uvwyz'], page=50, pool=list('uvwxyz'), h='Trace and write: the first letter.', ar='اخترِ الحرفَ الأوّلَ للكلمة'),
            trace('a b c d e f g h i j', page=46, h='Letters: Tracing and Writing', ar='تتبّعْ واكتب'),
        ]),
        lesson('ph2', 'Letters: Tracing and Writing', 'كتابة الحروف', (46, 50), badge='✍️', cast=CAST, auto=False, learn=[
            trace('apple bear cow', page=46), trace('fish goat hat', page=47), trace('kiwi lion monkey', page=48), trace('pen quilt rabbit', page=49), trace('vase wolf zebra', page=50),
        ]),
    ]

UNITS = [
    dict(n=0, t='Introduction', ar='المقدّمة: لغةُ الفصل', c='#5a6270', p=[2, 3], items=INTRO()),
    dict(n=1, t='My Friends', ar='أصدقائي', c='#e0592a', p=[4, 11], items=U1()),
    dict(n=2, t='My Body', ar='جسمي', c='#1f7ae0', p=[12, 19], items=U2()),
    dict(n=3, t='My Family', ar='عائلتي', c='#2f8f4a', p=[20, 27], items=U3()),
    dict(n=4, t='How Old Are You?', ar='كم عمرُك؟', c='#8a3ab8', p=[28, 35], items=U4()),
    dict(n=5, t="What's This? What's That?", ar='ما هذا؟ ما ذلك؟', c='#c8102e', p=[36, 43], items=U5()),
    dict(n=0, t='Phonics Practice', ar='تدريباتُ الأصوات', c='#d6457a', p=[44, 50], items=PHONICS()),
]
TOC_EXTRA = [
    {'t': 'مراجع الكتاب', 'items': [['Word List — قائمة الكلمات', 51], ['Picture Dictionary — القاموس المصوّر', 52], ['Audio Track Lists', 56]]},
    {'t': 'Workbook — كتاب التمارين', 'items': [['Workbook: Introduction', 61], ['Unit 1: My Friends', 63], ['Unit 2: My Body', 71], ['Unit 3: My Family', 79], ['Unit 4: How Old Are You?', 87], ["Unit 5: What's This? What's That?", 95]]},
]
