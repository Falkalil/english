"""Top Goal 2 — Student's Book (+ Workbook) — Part 1 (الفصل الدراسي الأول): Welcome + Units 1–4.
النصوص منقولة من صفحات الكتاب. الصفحة في PDF = المطبوعة + 4. الاستماع بتسجيلات الكتاب الأصلية (TOP GOAL 2 SB/WB)."""
from tgcommon import *

META = dict(
    title='Top Goal 2 – الإنجليزي – الفصل الدراسي الأول', short='Top Goal 2',
    sub='Student’s Book + Workbook · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='Top Goal 2 · الفصل الأوّل',
    name='Top Goal 2', badge='2', off=4, abcId='vocab',
    intro='تسجيلاتُ الكتابِ الأصليّة على كلِّ أيقونةِ سمّاعة، ومفرداتُ كلِّ وحدةٍ بنطقِها ومعناها، وقواعدُ وقصصٌ وأنشطةٌ وألعاب — كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['architect', 'enormous', 'journalist', 'recipe', 'calendar', 'flour'], creditTop=43.5, creditColor='#5b2a7a')

CAST = {'A': ['Student A', '#1a74b8', 'b1', '🙋‍♂️'], 'B': ['Student B', '#c03a8a', 'g1', '🙋‍♀️']}

V = {
 'W': W('ago|منذ|⏳; calendar|تقويم|📅; date|تاريخ|🗓️; early|مبكّر|🌅; late|متأخّر|⏰; month|شهر|🈷️; how long|كم المدة|⌛; time|وقت|🕐; year|سنة|🎆; January|يناير|❄️; February|فبراير|💌; March|مارس|🌱; April|أبريل|🌷; May|مايو|🌼; June|يونيو|☀️; July|يوليو|🏖️; August|أغسطس|🍉; September|سبتمبر|🎒; October|أكتوبر|🍂; November|نوفمبر|🍁; December|ديسمبر|⛄'),
 '1a': W('amazing|مذهل|🤩; enormous|ضخم|🐘; excellent|ممتاز|🏅; friendly|ودود|🤝; funny|مضحك|😂; important|مهمّ|❗; interesting|مثير للاهتمام|🧐; lovely|جميل ولطيف|🌸; lucky|محظوظ|🍀; noisy|صاخب|📢; popular|مشهور / محبوب|⭐; special|مميّز|💎; tidy|مرتّب|🧹; wonderful|رائع|🌈'),
 '1d': W('enjoy|يستمتع|😊; excited|متحمّس|🤗; horrible|فظيع|😖; messy|فوضوي|🌪️; ride|يركب|🎢; unfriendly|غير ودود|😠; unkind|قاسٍ / غير لطيف|👎; unlucky|سيّئ الحظ|🌧️; untidy|غير مرتّب|🗑️; unusual|غير عادي|🦄'),
 '2a': W('architect|مهندس معماري|📐; basement|قبو|🏚️; design|تصميم|✏️; entrance|مدخل|🚪; fridge|ثلاجة|🧊; gate|بوّابة|⛩️; key|مفتاح|🔑; layout|مخطّط|🗺️; materials|مواد|🧱; measurements|قياسات|📏; oven|فرن|🔥; phone|هاتف|📱; screen|شاشة|📺; Wi-Fi|واي فاي|📶'),
 '2d': W('actually|في الواقع|💬; corner|زاوية / ركن|📐; cushion|وسادة|🛋️; else|آخر / غير ذلك|➕; empty|فارغ|🫙; front|أمامي|⬆️; instead|بدلًا من ذلك|🔄; later|لاحقًا|⏭️; shelf|رفّ|📚; take|يستغرق / يأخذ|🤲'),
 '3a': W('actor|ممثّل|🎭; actress|ممثّلة|🎬; artist|فنّان|🎨; businesswoman|سيّدة أعمال|👩‍💼; driver|سائق|🚌; engineer|مهندس|👷; fashion designer|مصمّم أزياء|👗; flight attendant|مضيف طيران|🛫; journalist|صحفي|📰; manager|مدير|📋; mechanic|ميكانيكي|🔧; photographer|مصوّر|📷; pilot|طيّار|✈️; singer|مغنٍّ|🎤; waiter|نادل|🍽️'),
 '3d': W('airport|مطار|🛬; businessman|رجل أعمال|💼; factory|مصنع|🏭; gallery|معرض فنّي|🖼️; job|وظيفة|🧑‍💻; meeting|اجتماع|👥; news|أخبار|🗞️; office|مكتب|🏢; stage|مسرح / خشبة|🎪; work|عمل / يعمل|⚒️'),
 '4a': W('bake|يخبز|🍰; butter|زبدة|🧈; cookies|بسكويت|🍪; countertop|سطح المطبخ|🔲; fetch|يُحضِر|🏃; flour|دقيق|🌾; honey|عسل|🍯; ingredients|مكوّنات|🧺; recipe|وصفة|📜; smell|رائحة|👃; snack|وجبة خفيفة|🥨; sugar|سكّر|🍬; topping|إضافة فوق الطعام|🍓; yogurt|زبادي|🥛'),
 '4d': W('cut|يقطّع|🔪; dough|عجين|🫓; enough|كافٍ|✅; measure|يقيس|⚖️; mix|يخلط|🥣; pour|يصبّ|🫗; roll|يفرد / يلفّ|🌀; taste|يتذوّق / طعم|👅; stir|يحرّك|🥄'),
}

def U0():
    ut = 'Welcome!'
    return [
        lesson('w1', 'Welcome Back!', 'أهلًا بعودتك', (4, 7), unit_t=ut, badge='👋', cast=CAST, wbp=(120, 121), learn=[
            track('W.2', 'Listen and read.', 'استمعْ واقرأ', 5, ['Chorus: Hello everybody. Welcome back to school!', 'You’ll learn a whole lot more, and you’ll make some new friends, too!', 'The All Sorts are here again to help you through the year.', 'We’ll learn and create together. We’ll have fun, so have no fear!', 'You’ll learn new songs and games, and read new stories, too.', 'Just wait and see what the teachers have prepared for you!', 'HELLO!']),
            track('W.3', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 5),
            track('W.4', 'Listen, read, and answer.', 'استمعْ واقرأْ وأجِب', 6),
            track('W.5', 'Look, read, and match. Then listen and say.', 'انظرْ واقرأْ وصِلْ ثم استمعْ وقُل', 6),
            track('W.6', 'Look and complete. Then listen, check, and say.', 'انظرْ وأكملْ ثم استمعْ وتحقّق', 6),
            words(V['W'], page=6, h='Months and time words', ar='الشهورُ وكلماتُ الوقت'),
            track('W.7', 'Complete with your partner. Then listen, check, and say.', 'أكملْ مع زميلِك ثم استمعْ وتحقّق', 7),
        ], practice=[
            match(['132', '421', '795', '1,000', '508'], ['one hundred thirty-two', 'four hundred twenty-one', 'seven hundred ninety-five', 'one thousand', 'five hundred eight'], page=6, h='Look, read, and match.', ar='صِلِ العددَ بكتابتِه'),
            mcq([['What is 130 + 26?', ['one hundred fifty-six', 'one hundred sixty-five', 'one hundred fifty'], 0], ['What is 300 + 250?', ['five hundred fifty', 'five hundred five', 'three hundred fifty'], 0], ['What is 450 + 220?', ['six hundred seventy', 'six hundred seven', 'seven hundred sixty'], 0], ['What is 500 + 500?', ['one thousand', 'five hundred', 'one hundred'], 0], ['What is 270 + 230?', ['five hundred', 'four hundred', 'five hundred thirty'], 0]], page=7, h='Complete with your partner.', ar='احسبْ واخترِ العددَ مكتوبًا'),
            mcq([['Which month comes after March?', ['April', 'May', 'February'], 0], ['Which month comes before September?', ['August', 'October', 'July'], 0], ['Which is the last month of the year?', ['December', 'November', 'January'], 0]], page=6, h='Months of the year', ar='شهورُ السنة'),
        ]),
        lesson('w2', 'Do You Remember?', 'هل تتذكّر؟', (8, 9), unit_t=ut, badge='🔁', cast=CAST, wbp=(122, 123), learn=[
            grammar(['How many classes do you have on Wednesdays?', 'How long is the English lesson?', 'Tang woke up on Sunday at 8 a.m.', 'He is the tallest student.'], page=8, note='How many للعدد، وHow long للمدّة · الماضي البسيط · صيغةُ التفضيل العليا'),
        ], practice=[
            mcq([['___ classes do you have on Wednesdays?', ['How many', 'How long'], 0], ['___ is the lunch break?', ['How long', 'How many'], 0], ['___ teachers do you have this year?', ['How many', 'How long'], 0], ['___ students are in your class?', ['How many', 'How long'], 0], ['___ is your journey to school?', ['How long', 'How many'], 0], ['___ was your vacation?', ['How long', 'How many'], 0]], page=8, h='Read and complete with How long or How many.', ar='أكملْ بـ How long أو How many'),
            blank([['Tang', 'up on Sunday at 8 a.m.', 'woke', ['woke', 'wake', 'waked']], ['He', 'pancakes with eggs for breakfast.', 'ate', ['ate', 'eat', 'eated']], ['He', 'orange juice.', 'drank', ['drank', 'drink', 'drinked']], ['He', 'for a walk with Cha-Cha in the park.', 'went', ['went', 'go', 'goed']], ['They', 'a butterfly.', 'saw', ['saw', 'see', 'seed']], ['They', 'Hob and Bud.', 'met', ['met', 'meet', 'meeted']], ['He', 'his favorite book and then went to bed.', 'read', ['read', 'reads', 'reading']]], page=8, h='Look, read, and complete.', ar='أكملْ بالماضي البسيط'),
            blank([['He is the', 'student.', 'tallest', ['tallest', 'taller', 'tall']], ['This is the', 'classroom.', 'biggest', ['biggest', 'bigger', 'big']], ['She travels the', 'distance to get to school.', 'longest', ['longest', 'longer', 'long']], ['This is the', 'class for me.', 'easiest', ['easiest', 'easier', 'easy']], ['She is my', 'friend.', 'funniest', ['funniest', 'funnier', 'funny']]], page=9, h='Look, read, and complete.', ar='أكملْ بصيغةِ التفضيلِ العليا'),
        ]),
    ]

UT = {1: 'Unit 1 · Personal Interests', 2: 'Unit 2 · House Designs', 3: 'Unit 3 · Job Paths', 4: 'Unit 4 · Glorious Food'}

def U1():
    return unit(1, 10, 124, UT[1], CAST, {
        'a': dict(learn=[
            track('1.1', 'Listen, point, and write the names.', 'استمعْ وأشِرْ واكتبِ الأسماء', 10),
            track('1.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 10),
            words(V['1a'], page=10, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['I love playing hockey. → I loved the game on Saturday.', 'I win a lot of football games. → My team won last Saturday.', 'I don’t watch movies on Mondays. → I didn’t watch the movie because I was busy.', 'What days do you go to the youth center? → What day did you go last week?'], page=12, note='المضارعُ البسيط للعادات والحقائق، والماضي البسيط لأحداثٍ انتهت'),
            track('1.3', 'Read and choose the correct words. Then listen and check.', 'اخترِ الكلمةَ الصحيحة ثم استمعْ وتحقّق', 13),
            track('1.4', 'Listen to the poem again.', 'استمعْ إلى القصيدةِ مرّةً أخرى', 13),
        ], practice=[
            blank([['Join us in the', 'youth center!', 'enormous', ['enormous', 'noisy', 'lucky']], ['You can meet some', 'people, too!', 'friendly', ['friendly', 'messy', 'tidy']], ['The most', 'activity is the Friday movie night.', 'popular', ['popular', 'unkind', 'empty']], ['You can win a special prize if you’re', '!', 'lucky', ['lucky', 'noisy', 'tidy']], ['It can get', 'when everyone is talking and laughing.', 'noisy', ['noisy', 'lovely', 'lucky']], ['It’s important to make sure the space is', 'when they leave.', 'tidy', ['tidy', 'funny', 'popular']], ['We always read something', '.', 'interesting', ['interesting', 'enormous', 'lucky']], ['You always leave with', 'memories.', 'excellent', ['excellent', 'noisy', 'untidy']]], page=11, h='Read and complete.', ar='اقرأْ وأكمل'),
            mcq([['win → past', ['won', 'winned', 'wins'], 0], ['paint → past', ['painted', 'paint', 'painting'], 0], ['go → past', ['went', 'goed', 'gone'], 0], ['I ___ watch the movie because I was busy.', ['didn’t', 'don’t', 'doesn’t'], 0], ['What day ___ you go last week?', ['did', 'do', 'does'], 0]], page=12, h='Simple Present or Simple Past?', ar='المضارعُ أم الماضي؟'),
            check([['talk about my interests using new adjectives.', 'أتحدّثُ عن اهتماماتي بصفاتٍ جديدة'], ['use the Simple Present and the Simple Past.', 'أستعملُ المضارعَ والماضيَ البسيط']], page=13),
        ]),
        'b': dict(learn=[
            track('1.5', 'Listen and read the story. Choose a title.', 'استمعْ إلى القصةِ واقرأْها واخترْ عنوانًا', 14),
        ], practice=[
            mcq([['Choose a title for the story.', ['Making New Friends', 'Losing a Friend', 'The Video Game Tournament'], 0], ['What kind of relationship do Lia and Chloe have?', ['They have a very special friendship.', 'They are sisters.', 'They don’t know each other.'], 0], ['Why was Lia upset?', ['Chloe invited Ava to play on their day together.', 'Chloe’s house was messy.', 'She lost a video game.'], 0], ['How was Chloe’s house different from normal?', ['It was tidy.', 'It was noisy.', 'It was enormous.'], 0], ['How did Ava react when she met Lia?', ['She shook her hand and smiled.', 'She didn’t smile.', 'She left the room.'], 0], ['What do Lia and Ava both like?', ['the racing game', 'cooking', 'football'], 0]], page=14, h='Read again and answer the questions.', ar='اقرأْ مرّةً أخرى وأجِب'),
            write(prompt='Making new friends can be difficult because … · When I meet someone new, I … · When you talk to new people, it’s important to …', ideas=['Making new friends can be difficult because', 'When I meet someone new, I', 'it’s important to'], page=14, h='Social and Emotional Learning', ar='التعلّمُ الاجتماعيّ والعاطفيّ'),
        ]),
        'c': dict(learn=[
            track('1.6', 'Listen and check or cross. Correct the false sentences.', 'استمعْ وضعْ ✓ أو ✗ وصحِّحِ الخطأ', 15),
            dialog([['A', 'Hi … Welcome! What do you do?'], ['B', 'I’m a …'], ['A', 'Oh, wonderful! And when did you start?']], page=15, h='Use the information to role play a conversation.', ar='مثِّلِ المقابلةَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('1.7', 'Look, listen, and order the events.', 'انظرْ واستمعْ ورتِّبِ الأحداث', 16),
            track('1.8', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 16),
            words(V['1d'], page=16, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['I love fairs. I want to go again! (state verbs)', 'My cousin is playing there now. She is sending some photos right now. (action verbs)'], page=17, note='أفعالُ الحالة (like, love, want, need, know, be) لا تأتي عادةً بصيغة -ing'),
        ], practice=[
            sort(['State verbs — أفعالُ حالة', 'Action verbs — أفعالُ حركة'], [['like', 0], ['be', 0], ['need', 0], ['love', 0], ['want', 0], ['know', 0], ['write', 1], ['walk', 1], ['buy', 1], ['talk', 1], ['go', 1], ['do', 1]], page=17, h='Read and circle or underline.', ar='صنِّفْ: أفعالُ حالةٍ أم أفعالُ حركة؟'),
        ]),
        'e': dict(learn=[
            read('My Special Interest', ['Hello! My special interest is origami. It is an amazing art form. You can make wonderful models just with paper!', 'I started origami three years ago. Some kids were unkind to me at school and I didn’t have many friends.', 'After a horrible day, I found a book about origami on the sidewalk. So in the end, I was very lucky that day!', 'I found a new interest that made me very happy. I think it is very relaxing.', 'Here is an unusual result of doing origami. Normally I have a very untidy room because I don’t like cleaning it. But origami helped me to be tidy because I have to focus and be organized!', 'I go to an origami club every Thursday. Last month, I met a lovely group of friends there!', 'I think everyone should have a special interest because it makes life better. Bye! Rose'], page=18, h='Read the text.', ar='اقرأْ (نطقٌ آليّ — لا تسجيلَ لهذا النصِّ في الكتاب)'),
        ], practice=[
            mcq([['What is Rose’s special interest?', ['origami', 'painting', 'football'], 0], ['How did Rose’s interest start?', ['She found a book about origami on the sidewalk.', 'Her teacher gave her a book.', 'She saw a video at school.'], 0], ['What helped Rose to be tidy?', ['origami', 'her friends', 'her mom'], 0], ['When does Rose go to an origami club?', ['every Thursday', 'every Monday', 'every day'], 0]], page=18, h='Read again and answer the questions.', ar='أجِبْ عن الأسئلة'),
            blank([['not kind =', '', 'unkind', ['unkind', 'inkind', 'diskind']], ['not friendly =', '', 'unfriendly', ['unfriendly', 'disfriendly']], ['not tidy =', '', 'untidy', ['untidy', 'intidy']], ['not usual =', '', 'unusual', ['unusual', 'disusual']], ['not lucky =', '', 'unlucky', ['unlucky', 'inlucky']], ['not happy =', '', 'unhappy', ['unhappy', 'dishappy']]], page=19, h='Read and write: not + adjective = un- + adjective', ar='البادئة un- تعني «غير»'),
            write(prompt='Write an email about your special interest.', ideas=['I love it because', 'I started', 'An unusual result of doing'], model='My special interest is … I started … I love it because …', page=19, h='Write an email.', ar='اكتبْ بريدًا عن اهتمامِك'),
        ]),
        'f': dict(learn=[
            text('<p>اهتماماتٌ غيرُ عاديّةٍ حولَ العالم: Yarn bombing (الولايات المتحدة)، Toy voyaging (فرنسا)، Soap carving (تايلاند)، والسدو (السعودية).</p>', h='Integrated Learning: Social Studies', ar='التعلّمُ المتكامل', page=20),
            words(W('yarn bombing|تزيين الأشجار بالخيوط|🧶; toy voyaging|تصوير الألعاب في أماكن مميّزة|🧸; soap carving|النحت على الصابون|🧼; Al Sadu|السدو|🪢'), page=20, h='Unusual interests', ar='اهتماماتٌ غيرُ عاديّة'),
        ], practice=[
            tf([['Yarn bombing started in Texas, USA.', True], ['Some people believe toy voyaging started with a French movie.', True], ['People in Thailand make art from soap.', True], ['Al Sadu is a new art form in Saudi Arabia.', False, 'Al Sadu is one of the oldest art forms in Saudi Arabia.'], ['Bedouin women use wool to make Al Sadu.', True]], page=20, h='Read and say True or False.', ar='صحيحة أم خطأ؟'),
            mcq([['What is another word for “very big”?', ['enormous', 'lovely', 'tidy'], 0], ['What word describes a loud place?', ['noisy', 'lucky', 'special'], 0], ['Write the opposite of “kind”.', ['unkind', 'kindly', 'kinder'], 0], ['Where can you make art from soap?', ['in Thailand', 'in France', 'in Texas'], 0]], page=21, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def U2():
    return unit(2, 22, 136, UT[2], CAST, {
        'a': dict(learn=[
            track('2.1', 'Listen, point, and order the sections.', 'استمعْ وأشِرْ ورتِّبِ الأجزاء', 22),
            track('2.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 22),
            words(V['2a'], page=22, h='Vocabulary', ar='مفرداتُ الدرس'),
            track('2.3', 'Listen, read, and circle the parts of a house.', 'استمعْ واقرأْ وأحِطْ أجزاءَ المنزل', 23, ['Chorus: What’s in, what’s in your house? What’s in your house?', 'To get through the entrance, you have to find the key.', 'Once you’re through the gate, you can come and find me!', 'If you’re feeling hungry, see what’s in the fridge!', 'Turn the oven on or make a cold sandwich!', 'Downstairs is the basement, on the bottom floor.', 'There are bedrooms and living rooms. Who could ask for more?', 'If you want technology, turn on the Wi-Fi.', 'We have lots of screens. Have a look … Don’t be shy!']),
            track('2.4', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 23),
            grammar(['“I forgot to call the owner.” “I will call her now.”', '“We won’t come here again.”', '“Will you be here tomorrow?” “Yes, I think I will.”'], page=24, note='Subject + will / won’t + base form: للقراراتِ والأفعالِ المستقبليّة'),
        ], practice=[
            mcq([['This pizza was awful! I ___ buy it again!', ['won’t', 'will'], 0], ['I can’t find the keys! I ___ look in the entrance.', ['will', 'won’t'], 0], ['It’s so hot here! I ___ wear a coat.', ['won’t', 'will'], 0], ['The gate is locked. I ___ get the keys.', ['will', 'won’t'], 0], ['It’s dark in the basement. I ___ go without a flashlight.', ['won’t', 'will'], 0]], page=25, h='Complete using will or won’t.', ar='أكملْ بـ will أو won’t'),
            mcq([['We use will for …', ['future actions', 'something we decided before'], 0], ['We use won’t for …', ['something we just decided not to do', 'past actions'], 0]], page=24, h='Read and match.', ar='اقرأْ واخترْ'),
        ]),
        'b': dict(learn=[track('2.5', 'Listen and read the story. Then complete the sentences.', 'استمعْ إلى القصةِ واقرأْها ثم أكمل', 26)], practice=[
            mcq([['Choose a title.', ['Sophie’s New House', 'Sophie’s Singing', 'Sophie’s First Day at School'], 0], ['At the beginning, Sophie felt …', ['nervous', 'angry', 'tired'], 0], ['Her friends said the house is …', ['haunted', 'tiny', 'empty'], 0], ['Sophie’s new bedroom window has …', ['a slide', 'a fridge', 'a screen'], 0], ['Sophie heard some voices coming from …', ['the basement', 'the yard', 'the gate'], 0], ['Who was painting the walls?', ['three racoons', 'Sophie’s dad', 'the architect'], 0], ['What really happened?', ['It was a dream.', 'Sophie went to school.', 'The house was sold.'], 0]], page=26, h='Read and answer.', ar='أجِبْ من القصة'),
        ]),
        'c': dict(learn=[
            track('2.6', 'Listen and circle the animals that need a home on Mars.', 'استمعْ وأحِطِ الحيواناتِ التي تحتاجُ منزلًا على المريخ', 27),
            track('2.7', 'Listen again and choose the correct answers.', 'استمعْ مرّةً أخرى واخترِ الإجابات', 27),
            dialog([['A', 'Hi … I’m designing a home for a …'], ['B', 'Wow! What will it need?'], ['A', 'I think it will need … but it won’t need …']], page=27, h='Use the information to role play a conversation.', ar='مثِّلِ الحوارَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('2.8', 'Listen, look, and match the words to the speakers.', 'استمعْ وصِلِ الكلماتِ بالمتحدّثين', 28),
            track('2.9', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 28),
            words(V['2d'], page=28, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['I will tell my dad you don’t like fish. (will: a decision now)', 'She is going to come to my house after school. (be going to: a plan made before)', 'Are we going to watch a movie this evening?'], page=29),
        ], practice=[
            mcq([['“I am going to sleep at Luna’s house tonight.” This is …', ['a plan made before now', 'a decision made at that moment'], 0], ['“Charlotte doesn’t like fish, so I will ask for chicken instead.” This is …', ['a decision made at that moment', 'a plan made before now'], 0], ['We use ___ to talk about plans and arrangements.', ['be going to', 'will'], 0], ['We use ___ and won’t to talk about decisions made in the moment.', ['will', 'going to'], 0]], page=29, h='Read and complete.', ar='اقرأْ وأكمل'),
        ]),
        'e': dict(learn=[], practice=[
            mcq([['Kai is redesigning his bedroom because he …', ['won a competition', 'moved house', 'broke a window'], 0], ['What is Kai going to put in the corner?', ['big cushions', 'a slide', 'a shelf'], 0], ['What will replace the two small windows?', ['one big window', 'a door', 'a screen'], 0], ['Why doesn’t Kai ask for a slide?', ['Because he won’t use it.', 'Because it’s too big.', 'Because his mom said no.'], 0], ['What does Kai hope?', ['The builders finish before his birthday.', 'The builders never come.', 'He can move to a new house.'], 0]], page=30, h='Read and complete.', ar='اقرأْ رسالةَ Kai وأجِب'),
            sort(['V — verb', 'N — noun'], [['… is going to design his dream bedroom', 0], ['… draw the design he wants', 1], ['You can call me.', 0], ['You can give me a call.', 1], ['There was a shelf in the corner.', 1], ['The movie theater is going to screen my favorite movie!', 0], ['The dogs cornered me.', 0], ['There are three TV screens in my house.', 1]], page=31, h='Write V for verbs and N for nouns.', ar='فعلٌ أم اسم؟ (الكلمةُ نفسُها)'),
            write(prompt='Write an email to Young Architects and describe how you will change your bedroom.', ideas=['I’m going to change', 'I think I will', 'I won’t need'], page=31, h='Write an email.', ar='اكتبْ بريدًا'),
        ]),
        'f': dict(learn=[
            text('<p>مبانٍ للمستقبل: ملاعبُ كأسِ العالم ٢٠٣٤ في السعودية، وبرجُ جدّة الذي سيتجاوزُ ١٠٠٠ متر، ومنازلُ المدن الحديثة (The Farmhouse).</p>', h='Integrated Learning: Social Studies', ar='التعلّمُ المتكامل', page=32),
        ], practice=[
            tf([['Building designs will be the same in the future as they are now.', False], ['Architects will always build new stadiums for the World Cup.', False, 'They will improve the designs of existing ones.'], ['Architects will change the layout of the football stadium.', True], ['Jeddah Tower is empty inside for now.', True], ['The tower will be built with traditional materials, like wood.', False, 'Concrete, steel, and glass.'], ['In the Farmhouse, people will grow their own food.', True]], page=32, h='Read and check or cross.', ar='صحيحة أم خطأ؟'),
            mcq([['Who designs houses?', ['an architect', 'a mechanic', 'a waiter'], 0], ['What building will be more than 1,000 meters tall?', ['Jeddah Tower', 'the Farmhouse', 'a stadium'], 0], ['What do you need to get into a house?', ['a key', 'an oven', 'a cushion'], 0], ['What did Sophie find in her basement?', ['racoons', 'a fridge', 'a key'], 0]], page=33, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def U3():
    return unit(3, 34, 148, UT[3], CAST, {
        'a': dict(learn=[
            track('3.1', 'Look, listen, and complete.', 'انظرْ واستمعْ وأكمل', 34),
            track('3.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 34),
            words(V['3a'], page=34, h='Vocabulary', ar='مفرداتُ الدرس'),
            track('3.3', 'Listen, read, and circle the jobs.', 'استمعْ واقرأْ وأحِطِ المهن', 35, ['Hi. I’m an actor. I act in films and TV. I’m a school bus driver. Have you seen me?', 'Hello, I’m an artist. I love to draw and paint. I’m a businesswoman. I have a meeting; I can’t be late!', 'We live in your community, in your community!', 'Hey! I’m a fashion designer. I design the clothes that you wear. I help people build houses. I’m an engineer.', 'Hello. I’m a journalist. I talk about the news. I’m a manager of business people – don’t be confused!', 'Hey! I’m a mechanic. I fix your car if it breaks. I’m a photographer and pictures I take.', 'Hello. I’m a pilot. I fly airplanes. I’m a flight attendant. I’ll help you relax on the plane!', 'Hey! I’m a singer. I sing on TV. And I love to sing in concerts and make you happy!', 'Hello. I’m a waiter and I bring you food. If you like what you eat, then you’ll be in a good mood.']),
            track('3.4', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 35),
            grammar(['I am going to be an artist. (definite — 100%)', 'You may / may not fly all over the world. (possible — 50%)', 'She might / might not become an engineer. (unlikely — 30%)', 'He isn’t going to act on TV. (impossible — 0%)'], page=36),
        ], practice=[
            match(['mechanic', 'pilot', 'journalist', 'engineer', 'fashion designer', 'waiter'], ['fixes your car', 'flies airplanes', 'talks about the news', 'helps people build houses', 'designs the clothes that you wear', 'brings you food'], page=35, h='Who does what?', ar='صِلِ المهنةَ بعملِها'),
            mcq([['We use ___ when we are completely sure of a future plan.', ['(be) going to', 'might', 'may'], 0], ['We use ___ when a future plan is likely to happen.', ['may', 'might', 'isn’t going to'], 0], ['We use ___ when a future plan is very unlikely to happen.', ['might', 'going to', 'may'], 0]], page=36, h='Read and match.', ar='اقرأْ واخترْ'),
        ]),
        'b': dict(learn=[
            track('3.5', 'Read, listen, and check.', 'اقرأْ واستمعْ وتحقّق', 38, ['The College Application', 'Harper’s older sister, Emilia, is in her bedroom completing her college application form. She looks doubtful and sad.', '“What’s the matter, Emilia?” asks Harper.', '“I don’t know what I’m going to study in college,” says Emilia.', '“You are very good at drawing! That’s your talent. You may become a great artist, or you might be a fashion designer. I love the way you dress,” Harper answers.', '“You’re sweet, Harper, but artists don’t make much money. I’m not going to have a house and a family as an artist,” says Emilia.', '“Now you’re being silly, Emilia! Look at me. Tell me what’s more important: being rich and unhappy or enjoying what you do every day? You might not be rich, but you aren’t going to be poor either. What matters is that you’re going to be happy, and no money is better than that.”', 'Emilia looks at Harper with tears in her eyes. She hugs Harper and says, “You may be right. You’re a very smart kid. Thank you for your advice!”']),
        ], practice=[
            tf([['Emilia is excited about going to college.', False, 'She looks doubtful and sad.'], ['Emilia might be a good artist.', True], ['Harper says that Emilia is going to be poor as an artist.', False, 'You aren’t going to be poor either.'], ['Harper thinks happiness is more important than money.', True]], page=38, h='Read and check or cross.', ar='صحيحة أم خطأ؟'),
        ]),
        'c': dict(learn=[
            track('3.6', 'Listen and write T (true) or F (false). Correct the false sentences.', 'استمعْ واكتبْ T أو F', 39),
            dialog([['A', 'Hi … I’m going to move!'], ['B', 'Where are you going to move to?'], ['A', 'I’m going …']], page=39, h='Use the information to role play a conversation.', ar='مثِّلِ الحوارَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('3.7', 'Listen and match the people to the places.', 'استمعْ وصِلِ الأشخاصَ بأماكنِ عملِهم', 40),
            track('3.8', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 40),
            words(V['3d'], page=40, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['This is the theater, isn’t it?', 'You saw a famous actor here, didn’t you?', 'You don’t think that actor will come to town again, do you?'], page=41, note='جملةٌ مثبتة ← سؤالٌ ذيليٌّ منفيّ، وجملةٌ منفيّة ← سؤالٌ ذيليٌّ مثبت'),
        ], practice=[
            mcq([['That was an office, ___?', ['wasn’t it', 'was it', 'isn’t it'], 0], ['He is going to work here, ___?', ['isn’t he', 'is he', 'doesn’t he'], 0], ['You haven’t managed a team before, ___?', ['have you', 'haven’t you', 'did you'], 0], ['She enjoys taking photos, ___?', ['doesn’t she', 'does she', 'isn’t she'], 0], ['You aren’t a pilot, ___?', ['are you', 'aren’t you', 'do you'], 0]], page=41, h='Read and complete.', ar='أكملْ بالسؤالِ الذيليّ'),
        ]),
        'e': dict(learn=[], practice=[
            tf([['It’s easy to decide what to do in the future.', False], ['Specialists gave the information presented in the article.', True], ['We might eat more organic food in the future.', False, 'We might eat more processed food.'], ['Robots are going to be therapists in the future.', False, 'We are going to need therapists for robots.'], ['We won’t need software designers in the future.', False], ['There won’t be many jobs in the future.', False, 'There are many new jobs you might do.']], page=42, h='Read and write T (true) or F (false).', ar='صحيحة أم خطأ؟'),
            match(['specialist', 'archeologist', 'journalist', 'scientist', 'therapist', 'psychologist'], ['someone who is an expert', 'someone who studies objects of people who lived in the past', 'someone who reports the news', 'someone who is trained in science', 'someone who helps people mentally or physically', 'someone who studies people’s minds and behaviors'], page=43, h='Match the word to the definition.', ar='صِلِ الكلمةَ بتعريفِها'),
            blank([['cycle →', '', 'cyclist', ['cyclist', 'cycleist']], ['art →', '', 'artist', ['artist', 'artest']], ['pharmacy →', '', 'pharmacist', ['pharmacist', 'pharmacyist']], ['tour →', '', 'tourist', ['tourist', 'tourest']], ['novel →', '', 'novelist', ['novelist', 'novelest']], ['economy →', '', 'economist', ['economist', 'economyist']]], page=43, h='Read and write: -ist', ar='كوِّنِ المهنةَ بإضافة -ist'),
        ]),
        'f': dict(learn=[
            track('3.9', 'Listen and complete.', 'استمعْ وأكمل', 44),
        ], practice=[
            blank([['The workforce refers to everyone who has a', 'or is looking for work.', 'job', ['job', 'factory', 'future']], ['Jobs can change because of new technology and what businesses', '.', 'need', ['need', 'managers', 'job']], ['In Saudi Arabia, more people are working as doctors, engineers, and', '.', 'managers', ['managers', 'factory', 'technology']], ['There will be more jobs in', ', like artificial intelligence.', 'technology', ['technology', 'need', 'job']], ['People who work in a', 'may need to learn new skills.', 'factory', ['factory', 'future', 'managers']], ['Workers need to keep learning to be ready for the', '.', 'future', ['future', 'factory', 'need']]], page=44, h='Listen and complete.', ar='استمعْ إلى التسجيلِ ثم أكمل'),
            mcq([['What do you call someone who flies planes?', ['a pilot', 'a driver', 'a waiter'], 0], ['What do you call someone who takes professional photos?', ['a photographer', 'an artist', 'a journalist'], 0], ['Who works at an airport?', ['a flight attendant', 'a mechanic', 'an actor'], 0], ['A person who is taking a tour is a …', ['tourist', 'tour', 'touring'], 0]], page=45, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def U4():
    return unit(4, 46, 160, UT[4], CAST, {
        'a': dict(learn=[
            track('4.1', 'Listen and point. Circle what you need to make the food.', 'استمعْ وأشِرْ وأحِطْ ما تحتاجُه', 46),
            track('4.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 46),
            words(V['4a'], page=46, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['We should turn the oven on.', 'You should not / shouldn’t use too much sugar.', 'Should I use eggs in the mixture?', 'We had better check the recipe again.', 'You had better not make a mess!'], page=48, note='should للنصيحة، وhad better للتحذير'),
            track('4.3', 'Listen and read. Circle the advice and underline the warnings.', 'استمعْ واقرأْ: أحِطِ النصائحَ وضعْ خطًّا تحتَ التحذيرات', 49, ['Chorus: Do you want to bake a cake? Bake a cake, bake a cake? You won’t make any mistakes! If you follow my advice.', 'You’d better not forget the sugar to make the cake sweet.', 'You shouldn’t add too much, though, so it’s not too sweet to eat!', 'You should buy all your ingredients before you begin.', 'You’d better wash your hands. You have dirt on your skin!', 'You should bake the cake in the oven, and watch the mixture rise.', 'You’d better watch the clock, or you’ll get a big surprise!']),
            track('4.4', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 49),
        ], practice=[
            ordr(['We had better add more water.', 'You should not mix water and milk.', 'We had better not forget to add chocolate.', 'Should I use sugar in the mixture?'], page=48, h='Read and write full sentences.', ar='رتِّبْ لتكوِّنَ جملًا كاملة'),
            sort(['Advice — نصيحة', 'Warning — تحذير'], [['You should buy all your ingredients before you begin.', 0], ['You shouldn’t add too much sugar.', 0], ['You should bake the cake in the oven.', 0], ['You’d better wash your hands.', 1], ['You’d better not forget the sugar.', 1], ['You’d better watch the clock.', 1]], page=49, h='Circle the advice and underline the warnings.', ar='نصيحةٌ أم تحذير؟'),
        ]),
        'b': dict(learn=[track('4.5', 'Read and listen to check. Then scan the story to answer the questions.', 'استمعْ وتحقّقْ ثم أجِب', 50)], practice=[
            mcq([['Where is Layla?', ['in her cooking class', 'at home', 'at a restaurant'], 0], ['Who is Thelma?', ['Layla’s friend', 'Layla’s teacher', 'Layla’s sister'], 0], ['What does Thelma not want Layla to use?', ['broccoli', 'sugar', 'carrots'], 0], ['What is the first ingredient Layla tries in her cookies?', ['garlic', 'onion', 'carrot'], 0], ['What is the teacher’s advice?', ['try carrots', 'use more butter', 'stop baking'], 0], ['How much time does Layla have to make her carrot cookies?', ['15 minutes', '50 minutes', 'an hour'], 0], ['What does Thelma think of Layla’s new cookies?', ['She should sell them.', 'They smell horrible.', 'They need more sugar.'], 0]], page=50, h='Scan the story to answer the questions.', ar='أجِبْ من القصة'),
        ]),
        'c': dict(learn=[
            track('4.6', 'Listen and choose the correct answers.', 'استمعْ واخترِ الإجاباتِ الصحيحة', 51),
            dialog([['A', 'Hi, Doctor. I feel really ill. What should I do?'], ['B', 'You’d better sit down. What do you eat?'], ['A', 'Yesterday I ate …']], page=51, h='Use the information to role play a conversation.', ar='مثِّلِ الحوارَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('4.7', 'Look, listen, and order the steps.', 'انظرْ واستمعْ ورتِّبِ الخطوات', 52),
            track('4.8', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 52),
            words(V['4d'], page=52, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['If you want a sweet snack, you add sugar.', 'Add sugar if you want a sweet snack.', 'If we don’t have sugar, we use honey.'], page=53, note='الشرطيّة الصفريّة: If + مضارع بسيط، مضارع بسيط — لحقائقَ صحيحةٍ دائمًا'),
        ], practice=[
            ordr(['If you don’t like cookies, bake a cake.', 'If you don’t have enough sauce, you add water.', 'I add more flour if the dough is wet.', 'Try yogurt with fruit if you want a sweet snack.'], page=53, h='Order the words to make sentences.', ar='رتِّبِ الكلماتِ لتكوِّنَ جملة'),
        ]),
        'e': dict(learn=[], practice=[
            tf([['Water is good for your body and keeps you awake.', True], ['You should skip meals.', False, 'You shouldn’t skip meals.'], ['You’d better not eat after 7 p.m.', True], ['Old meat can make you sick.', True], ['Eating sugar helps when your head hurts.', False, 'Water helps when your head hurts.'], ['Meat smells bad if it is fresh.', False]], page=54, h='Read again. Then correct the sentences.', ar='صحيحة أم خطأ؟'),
            sort(['Noun — اسم', 'Verb — فعل'], [['If you don’t like the smell, throw it away!', 0], ['You shouldn’t eat meat that smells bad.', 1], ['If you don’t like the taste of water, mix in some fruits.', 0], ['Fresh ingredients taste better.', 1]], page=55, h='smell / taste: noun or verb?', ar='smell وtaste: اسمٌ أم فعل؟'),
        ]),
        'f': dict(learn=[
            text('<p>الغذاءُ المتوازن: النشويّات، والخضراواتُ والفواكه، والبروتينات، ومنتجاتُ الألبان، والأطعمةُ الدهنيّة (بكمياتٍ قليلة).</p>', h='Integrated Learning: Natural Science', ar='التعلّمُ المتكامل', page=56),
        ], practice=[
            mcq([['What does a “balanced diet” mean?', ['eating the right amount of everything', 'eating only salads', 'eating only meat'], 0], ['What kind of food is pasta?', ['a starch', 'a protein', 'dairy'], 0], ['What protein can you eat if you don’t eat meat?', ['beans or eggs', 'butter', 'sugar'], 0], ['What should you only put a little bit of on bread?', ['butter', 'cheese', 'honey'], 0], ['Which food type should we only eat a small amount of?', ['fatty foods', 'vegetables and fruit', 'starches'], 0]], page=56, h='Read and answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['Which ingredient did everyone love in Layla’s cookies?', ['carrot', 'garlic', 'onion'], 0], ['Where in the kitchen can you prepare food and mix ingredients?', ['on the countertop', 'in the fridge', 'on the shelf'], 0], ['Why is breakfast important?', ['It gives you energy.', 'It helps you sleep.', 'It tastes great.'], 0]], page=57, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })

def VOCAB():
    allw = sum((V[k] for k in ['W', '1a', '1d', '2a', '2d', '3a', '3d', '4a', '4d']), [])
    return [lesson('vocab', 'Vocabulary — Part 1', 'مفرداتُ الفصلِ الأوّل', (112, 112), badge='📚', cast=CAST, learn=[
        text('<p>كلُّ مفرداتِ الوحداتِ من فهرسِ الكتاب (Vocabulary ص ١١٢): اضغطْ أيَّ كلمةٍ لتسمعَ نطقَها.</p>', h='Vocabulary', ar='المفردات', page=112),
        words(V['W'], page=6, h='Welcome!', ar='أهلًا بعودتك'),
        words(V['1a'] + V['1d'], page=10, h='Unit 1 · Personal Interests', ar='الوحدة الأولى'),
        words(V['2a'] + V['2d'], page=22, h='Unit 2 · House Designs', ar='الوحدة الثانية'),
        words(V['3a'] + V['3d'], page=34, h='Unit 3 · Job Paths', ar='الوحدة الثالثة'),
        words(V['4a'] + V['4d'], page=46, h='Unit 4 · Glorious Food', ar='الوحدة الرابعة'),
    ], auto=False)]

UNITS = [
    dict(n=0, t='Welcome!', ar='أهلًا بعودتك', c='#e0592a', p=[4, 9], items=U0()),
    dict(n=1, t='Personal Interests', ar='الاهتمامات الشخصيّة', c='#1f7ae0', p=[10, 21], items=U1()),
    dict(n=2, t='House Designs', ar='تصاميمُ المنازل', c='#2f8f4a', p=[22, 33], items=U2()),
    dict(n=3, t='Job Paths', ar='المساراتُ المهنيّة', c='#8a3ab8', p=[34, 45], items=U3()),
    dict(n=4, t='Glorious Food', ar='طعامٌ رائع', c='#c8102e', p=[46, 57], items=U4()),
    dict(n=0, t='Vocabulary', ar='المفردات', c='#0f8b8d', p=[112, 112], items=VOCAB()),
]
TOC_EXTRA = [
    {'t': 'Workbook — كتاب التمارين', 'items': [['Workbook (الغلاف)', 117], ['Welcome!', 120], ['Unit 1: Personal Interests', 124], ['Unit 2: House Designs', 136], ['Unit 3: Job Paths', 148], ['Unit 4: Glorious Food', 160]]},
]
