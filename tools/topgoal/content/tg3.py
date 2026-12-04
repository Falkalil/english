"""Top Goal 3 — Student's Book (+ Workbook) — Part 1 (الفصل الدراسي الأول): Welcome + Units 1–4.
النصوص منقولة من صفحات الكتاب. الصفحة في PDF = المطبوعة + 4. الاستماع بتسجيلات الكتاب الأصلية (TOP GOAL 3 SB/WB):
ملفاتُ الصوت مرقّمةٌ بخلافِ أرقامِ الكتاب أحيانًا، فرُبِطت بحسبِ ما يُعلنُه كلُّ تسجيل (الوحدة/الصفحة/التمرين) — انظر w/tg3/tracks.json."""
from tgcommon import *

META = dict(
    title='Top Goal 3 – الإنجليزي – الفصل الدراسي الأول', short='Top Goal 3',
    sub='Student’s Book + Workbook · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='Top Goal 3 · الفصل الأوّل',
    name='Top Goal 3', badge='3', off=4, abcId='vocab',
    intro='تسجيلاتُ الكتابِ الأصليّة على كلِّ أيقونةِ سمّاعة، ومفرداتُ كلِّ وحدةٍ بنطقِها ومعناها، وقواعدُ وقصصٌ وأنشطةٌ وألعاب — كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['extinct', 'pharmacy', 'invitation', 'satellite', 'firefighter', 'tortoise'], creditTop=43.5, creditColor='#6a2c91', iconBox=(150, 500, 1045, 1395))

CAST = {'A': ['Student A', '#1a74b8', 'b1', '🙋‍♂️'], 'B': ['Student B', '#c03a8a', 'g1', '🙋‍♀️']}

V = {
 'W': W('agree|يوافق|🤝; at the moment|في الوقت الحالي|⏱️; cookie|بسكويت|🍪; gate|بوّابة|⛩️; glass|كوب زجاجي|🥛; Go away!|ابتعد!|🙅; helmet|خوذة|⛑️; if you want|إذا أردت|👌; in a minute|بعد دقيقة|⏳; journalist|صحفي|📰; last name|اسم العائلة|🪪; No problem!|لا مشكلة!|👍; storyboard|لوحة القصة المصوّرة|🎞️; taxi|سيارة أجرة|🚕; tie|ربطة عنق|👔'),
 '1a': W('beetle|خنفساء|🪲; butterfly|فراشة|🦋; creature|مخلوق|🐾; dinosaur|ديناصور|🦖; extinct|منقرض|🦴; furry|كثيف الفرو|🧸; heavy|ثقيل|🏋️; insect|حشرة|🐜; look like|يشبه|👀; quiet|هادئ|🤫; tortoise|سلحفاة برّية|🐢; touch|يلمس|✋; wild|برّي|🐅; wing|جناح|🪽'),
 '1d': W('camel|جمل|🐪; desert|صحراء|🏜️; eagle|نسر|🦅; fur|فرو|🦊; journey|رحلة|🧭; look after|يعتني بـ|🤲; nest|عشّ|🪺; octopus|أخطبوط|🐙; pond|بركة|💧; swan|بجعة|🦢; scratch|يحكّ|💅'),
 '2a': W('bandage|ضمادة|🩹; break|يكسر|🦴; broken|مكسور|💔; burn|يحرق|🔥; cut|يجرح / يقطع|🔪; elbow|مرفق|💪; fall over|يسقط أرضًا|🤕; finger|إصبع|☝️; hand|يد|✋; knee|ركبة|🦵; knife|سكّين|🗡️; medicine|دواء|💊; pharmacy|صيدلية|🏥; soap|صابون|🧼; sore|مؤلم|😣; toe|إصبع القدم|🦶; X-ray|أشعة سينية|🩻'),
 '2d': W('bread|خبز|🍞; cereal|حبوب الإفطار|🥣; egg|بيضة|🥚; fork|شوكة|🍴; jam|مربّى|🫙; milk|حليب|🥛; olive|زيتون|🫒; pepper|فلفل أسود|🌶️; pizza|بيتزا|🍕; salt|ملح|🧂; spoon|ملعقة|🥄; strawberry|فراولة|🍓; delicious|لذيذ|😋; restaurant|مطعم|🍽️'),
 '3a': W('bored|يشعر بالملل|🥱; classical|كلاسيكي|🎼; concert|حفلة موسيقية|🎤; drum|طبل|🥁; festival|مهرجان|🎪; instrument|آلة موسيقية|🎷; invitation|دعوة|💌; jazz|موسيقى الجاز|🎺; join (a club)|ينضمّ (إلى نادٍ)|➕; member|عضو|🪪; online|عبر الإنترنت|🌐; oud|عود|🪕; prize|جائزة|🏆; program|برنامج|📋; traditional|تقليدي|🏺; tune|لحن|🎶; violin|كمان|🎻'),
 '3d': W('chess|شطرنج|♟️; experiment|تجربة علمية|🧪; magazine|مجلة|📖; midday|منتصف النهار|☀️; midnight|منتصف الليل|🌙; poetry|شِعر|📝; puzzle|أحجية|🧩; pyramid|هرم|🔺; stamp|طابع بريد|📮'),
 '4a': W('AI specialist|أخصائي ذكاء اصطناعي|🤖; artificial intelligence|الذكاء الاصطناعي|🧠; astronaut|رائد فضاء|👨‍🚀; cybersecurity analyst|محلّل أمن سيبراني|🔐; design|يصمّم|✏️; Earth|الأرض|🌍; planet|كوكب|🪐; robotics engineer|مهندس روبوتات|🦾; rocket|صاروخ|🚀; satellite|قمر صناعي|🛰️; space|الفضاء|🌌; video message|رسالة فيديو|📹'),
 '4d': W('ambulance|سيارة إسعاف|🚑; business|عمل تجاري|💼; fire|حريق|🔥; fire station|مركز الإطفاء|🏚️; fire truck|سيارة إطفاء|🚒; firefighter|رجل إطفاء|🧑‍🚒; missing|مفقود|❓; police officer|شرطي|👮; police station|مركز الشرطة|🚓'),
}


def xtrack(id, lab, h=None, ar=None, page=None, text=None):
    """تسجيلٌ أصليٌّ إضافيّ بلا رقمٍ مطبوعٍ في الكتاب (مثل: Karaoke أو «استمع مرة أخرى»)"""
    return {k: v for k, v in {'type': 'track', 'id': id, 'lab': lab, 'h': h, 'ar': ar, 'page': page, 'text': text}.items() if v is not None}


SONG_W = ['Chorus: Welcome back, welcome back! We’re so happy to see you!', 'Another course, another year and we’ll be here to see you through.', 'Welcome back, welcome back! We’re excited to greet you!', 'Another course, another year and your friends are here to help you, too.', 'Welcome all your classmates, to old friends, and new ones, too.', 'Hello to all the teachers, who have planned an exciting year for you.', 'Welcome all the All Sorts who can’t wait to start the year!', 'We’ll work and play together, so, let’s hear a great big cheer.', 'Hooray! Hooray! Hey, hey hooray!']


def U0():
    ut = 'Welcome!'
    return [
        lesson('w1', 'Welcome Back!', 'أهلًا بعودتك', (4, 7), unit_t=ut, badge='👋', cast=CAST, wbp=(120, 121), learn=[
            words(V['W'][:2] + V['W'][2:4] + V['W'][6:7] + V['W'][9:10] + V['W'][12:15], page=4, h='Look and find.', ar='انظرْ وابحثْ: كلماتُ المراجعة'),
            track('W.2', 'Listen and read.', 'استمعْ واقرأ', 5, SONG_W),
            track('W.3', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 5),
            xtrack('SB-W.3k', 'Karaoke · Track W.3', 'Karaoke: sing the song.', 'موسيقى الأنشودةِ بدونِ غناء — أنشِدْ أنت', 5),
            track('W.4', 'Listen, read, and say what the All Sorts are doing.', 'استمعْ واقرأْ وقُلْ ماذا يفعلُ الأصدقاء', 6),
            track('W.5', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 6),
            words([x for x in V['W'] if x[0] in ('agree', 'at the moment', 'glass', 'Go away!', 'if you want', 'in a minute', 'last name', 'No problem!')], page=6, h='New phrases', ar='عباراتٌ جديدة'),
        ], practice=[
            match(['glass', 'if you want', 'agree', 'no problem', 'Go away!', 'at the moment', 'in a minute'], ['an object you keep a drink in', '“I’m happy to if you are!”', 'having the same opinion as someone else', '“That’s fine!”', '“I don’t want you here!”', 'right now', 'very soon'], page=7, h='Look and write. Then match.', ar='صِلِ العبارةَ بمعناها'),
            spell([['agree', '🤝'], ['glass', '🥛'], ['minute', '⏳'], ['problem', '👍']], page=7, h='Unscramble the letters.', ar='رتِّبِ الحروفَ لتكوِّنَ الكلمة'),
        ]),
        lesson('w2', 'Do You Remember?', 'هل تتذكّر؟', (8, 9), unit_t=ut, badge='🔁', cast=CAST, wbp=(122, 123), learn=[
            grammar(['How do you usually get to school? — I usually get to school by bus.', 'How are you getting to school this week? — This week I’m getting to school by car.', 'Nova has the longest hair. Mia has longer hair than Ann.', 'I am going to see my grandma on Monday. I may go to the park on Tuesday.'], page=8, note='المضارعُ البسيط للعادات، والمضارعُ المستمرّ لما يحدثُ الآن/هذا الأسبوع · الماضي البسيط والمستمرّ · المقارنة · المستقبل (will, be going to, may, might)'),
        ], practice=[
            blank([['Sofia usually', 'her bike to school,', 'rides', ['rides', 'is riding', 'ride']], ['but this week she', 'the bus because of the weather.', 'is taking', ['is taking', 'takes', 'take']], ['It', 'a lot at the moment!', 'is raining', ['is raining', 'rains', 'rain']], ['She usually', 'a different book every week.', 'reads', ['reads', 'is reading', 'read']], ['Now she', 'a book about traveling.', 'is reading', ['is reading', 'reads', 'read']], ['So today I', 'next to her!', 'am sitting', ['am sitting', 'sit', 'sits']]], page=8, h='Read and complete with the Simple Present or Present Progressive.', ar='أكملْ بالمضارعِ البسيط أو المستمرّ'),
            mcq([['What time ___ up today?', ['did you wake', 'were you waking'], 0], ['___ about anything when you woke up?', ['Were you dreaming', 'Did you dream'], 0], ['What ___ for breakfast this morning?', ['did you eat', 'were you eating'], 0], ['Were you hungry before you ___ it?', ['ate', 'were eating'], 0], ['What ___ at 6 p.m. yesterday?', ['were you doing', 'did you do'], 0], ['How did you feel while you ___ it?', ['were doing', 'did'], 0]], page=8, h='Choose the correct option.', ar='اخترِ الصيغةَ الصحيحة'),
            mcq([['Nova has the ___ hair.', ['longest', 'longer', 'long'], 0], ['Mia has ___ hair than Ann.', ['longer', 'longest', 'more long'], 0], ['I ___ see my grandma on Monday. (a plan)', ['am going to', 'might', 'may'], 0], ['I ___ go to a family party on Saturday, but I’m not sure.', ['might', 'am going to', 'will'], 0]], page=9, h='Comparatives and future forms', ar='المقارنةُ وصيغُ المستقبل'),
        ]),
    ]


UT = {1: 'Unit 1 · Living Things', 2: 'Unit 2 · Lifestyles', 3: 'Unit 3 · Interests', 4: 'Unit 4 · Professions'}

CHANT1 = ['Chorus: What is known about creatures, big and small? What do you know about creatures, about them all?', 'Some live on the land, some live in the trees, some fly in the sky, some swim in the sea.', 'I know butterflies are colorful and bright, I know beetles are heavy and strong.', 'I know some insects have wings and can fly, and some are very long.', 'I know dinosaurs are now extinct, their bones are found deep in the ground.', 'I know cute furry foxes live outside, and in the wild they are found.']


def U1():
    return unit(1, 10, 124, UT[1], CAST, {
        'a': dict(learn=[
            track('1.1', 'Listen, read, and check the creatures the speakers are interested in.', 'استمعْ واقرأْ وحدِّدِ المخلوقات', 10),
            track('1.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 10),
            words(V['1a'], page=10, h='Vocabulary', ar='مفرداتُ الدرس'),
            track('1.3', 'Listen, read, and circle the creatures.', 'استمعْ واقرأْ وأحِطِ المخلوقات', 11, CHANT1),
            track('1.4', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 11),
            grammar(['Active: Beetles eat insects. → Passive: Insects are eaten by beetles.', 'Active: People don’t see wild animals in houses. → Passive: Wild animals aren’t seen (by people) in houses.', 'Active: Do we find dinosaur bones on the Moon? → Passive: Are dinosaur bones found (by us) on the Moon?'], page=12, note='المبنيّ للمجهول: am/is/are + التصريف الثالث للفعل — نركّزُ فيه على الفعلِ لا على الفاعل'),
        ], practice=[
            mcq([['Insects are eaten by other animals.', ['Other animals eat insects.', 'Insects eat other animals.'], 0], ['Butterflies aren’t seen in cold seasons.', ['We don’t see butterflies in cold seasons.', 'Butterflies don’t see in cold seasons.'], 0], ['Are tortoises found in the mountains?', ['Do we find tortoises in mountains?', 'Do tortoises find mountains?'], 0]], page=12, h='Read and check the sentence with a similar meaning.', ar='اخترِ الجملةَ التي لها المعنى نفسُه'),
            mcq([['Beetles ___ by butterflies.', ['aren’t eaten', 'don’t eat'], 0], ['Are butterflies ___ in hot places?', ['seen', 'see'], 0], ['Dinosaur bones ___ by scientists.', ['are studied', 'study'], 0], ['Are some wild animals ___ by people?', ['hunted', 'hunt'], 0], ['Dinosaurs ___ in the wild today.', ['aren’t found', 'don’t find'], 0]], page=13, h='Choose the correct option.', ar='اخترِ الصيغةَ الصحيحة'),
            blank([['Many animals', 'by people for food.', 'are hunted', ['are hunted', 'hunt', 'is hunted']], ['Some', 'by the law, such as the Arabian leopard.', 'are protected', ['are protected', 'protect', 'is protected']], ['Other creatures and insects', 'by chemicals,', 'are hurt', ['are hurt', 'hurt', 'is hurt']], ['or they', 'by larger animals.', 'are eaten', ['are eaten', 'eat', 'eaten']], ['They live in dangerous places where they', 'food or water.', 'aren’t given', ['aren’t given', 'don’t give', 'isn’t given']], ['Sometimes, they', 'by kind people', 'are saved', ['are saved', 'save', 'saved']]], page=13, h='Read and fill in the blanks.', ar='أكملْ بالمبنيِّ للمجهول'),
        ]),
        'b': dict(learn=[
            track('1.5', 'Read, listen, and check.', 'اقرأْ واستمعْ وتحقّق', 14),
        ], practice=[
            sort(['Seen in the Park', 'Not Seen in the Park'], [['beetle', 0], ['tortoise', 0], ['cat', 0], ['dinosaur', 1], ['butterfly', 1], ['tiger', 1]], page=14, h='Write the words in the correct chart.', ar='ماذا رأى Oli وAmber في الحديقة فعلًا؟'),
            mcq([['Who are Oli and Amber?', ['a brother and his younger sister', 'two classmates', 'a father and his daughter'], 0], ['What was “the dinosaur” really?', ['a tortoise', 'a cat', 'a beetle'], 0], ['What did Oli think was a tiger?', ['a cat', 'a dog', 'a fox'], 0], ['Why can’t dinosaurs be seen anymore?', ['They’re extinct.', 'They are hiding.', 'They live in the sea.'], 0], ['What did Amber tell her mom?', ['“Oli ate a beetle!”', '“We saw a real tiger!”', '“We lost our way.”'], 0]], page=14, h='Read the story and answer.', ar='أجِبْ من القصة'),
        ]),
        'c': dict(learn=[
            track('1.6', 'Listen and check or cross the sentences. Then correct the mistakes.', 'استمعْ وضعْ ✓ أو ✗ وصحِّحِ الأخطاء', 15),
            dialog([['A', 'Hi … What do you do?'], ['B', 'I’m a zoologist. I look after …'], ['A', 'That’s interesting! Do you work in a zoo or in the wild?']], page=15, h='Use the information to role play an interview.', ar='مثِّلِ المقابلةَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('1.7', 'Listen, read, and number the pictures.', 'استمعْ واقرأْ ورقِّمِ الصور', 16),
            track('1.8', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 16),
            words(V['1d'][:10], page=16, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['The desert is where camels live.', 'Are those the trees where the monkeys play?', 'That’s where the birds lay their eggs!'], page=17, note='where للإشارة إلى مكان: is للمكانِ الواحد، وare لأكثرَ من مكان'),
        ], practice=[
            ordr(['The jungle is where tigers hunt.', 'The trees are where monkeys play.', 'The ocean is where dolphins are found.', 'The forest is where bears live.', 'The conservation center is where animals are protected.'], h='Order the words to make sentences.', page=17),
        ]),
        'e': dict(learn=[
            read('Different Animal Environments', ['Do you know where different animals live? Let us tell you about three different animal environments.', 'Water-based: Some animals, like the shark, octopus, or fish, live in the ocean. That’s where the water is most salty and cold. These animals can breathe underwater! Many fish are eaten by sharks deep underwater. Others live in rivers, which is where many small fish are found, or in ponds and lakes. Swans don’t breathe underwater, but they swim on top of it.', 'Desert-based: The desert is where the sun is really hot and there isn’t much rain, so not all animals can have their home there. Camels, snakes, and tortoises all live in the desert. If you wanted to see them, you would have to put on strong sun protection and drink lots of water!', 'Forest-based: Forests are full of trees and offer lots of fresh food for the animals. You might find lots of different nests in the trees – that’s where birds lay their eggs. The forest floor is where you might find lots of insects, as well as bigger animals, like tigers.'], page=18, ar='اقرأْ (نطقٌ آليّ — لا تسجيلَ لهذا النصِّ في الكتاب)'),
        ], practice=[
            mcq([['What does the article describe?', ['where animals live', 'what animals eat', 'how animals sleep'], 0], ['How many types of homes does it describe?', ['three', 'two', 'four'], 0], ['Where can water-based animals live?', ['in oceans, rivers, ponds, and lakes', 'only in the ocean', 'in the desert'], 0], ['What kind of animal is a camel?', ['desert-based', 'water-based', 'forest-based'], 0], ['What climate does a desert have?', ['really hot with not much rain', 'cold and salty', 'wet with lots of trees'], 0], ['What might you find in forest trees?', ['nests', 'sharks', 'camels'], 0]], page=18, h='Read and answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['Sharks eat fish. → Fish ___ by sharks.', ['are eaten', 'eat', 'is eaten'], 0], ['Camels store fat in their bodies. → Fat ___ in camels’ bodies.', ['is stored', 'are stored', 'stores'], 0], ['We see insects in forests. → Insects ___ in forests.', ['are seen', 'see', 'is seen'], 0], ['Dogs eat bones. → Bones ___ by dogs.', ['are eaten', 'eat', 'are eat'], 0]], page=19, h='Write sentences in the passive.', ar='حوِّلْ إلى المبنيِّ للمجهول'),
            write(prompt='Research one of the animals. Write about its environment.', ideas=['This animal lives in a', 'is where', 'are found'], page=19, h='Write about an animal environment.', ar='اكتبْ عن بيئةِ حيوان'),
        ]),
        'f': dict(learn=[
            text('<p>صفاتُ الحيوانات (Traits) ثلاثة: أجزاءُ الجسم (الجمل وسنامُه، والبطريق وجناحاه)، وغطاءُ الجسم (فروُ الدبِّ القطبيِّ الأبيض، والحرباءُ التي تغيّرُ لونَها)، والسلوك (الراكون يأكلُ أيَّ طعام، والأخطبوطُ يستعملُ الأدوات).</p>', h='Integrated Learning: Natural Science', ar='التعلّمُ المتكامل', page=20),
        ], practice=[
            mcq([['How many kinds of traits are there in the text?', ['three', 'two', 'four'], 0], ['How long can a camel live without drinking?', ['seven months', 'seven days', 'seven years'], 0], ['What do penguins have to help them swim?', ['wings they use as flippers', 'long legs', 'thick fur'], 0], ['What can chameleons change?', ['their color', 'their size', 'their legs'], 0], ['Which animal can eat anything?', ['the raccoon', 'the camel', 'the penguin'], 0], ['What have octopuses learned to use?', ['tools', 'phones', 'nests'], 0]], page=20, h='Read the text again and answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['What is the name of a colorful insect with wings?', ['butterfly', 'beetle', 'tortoise'], 0], ['What is a hot place where camels live?', ['the desert', 'the ocean', 'the forest'], 0], ['Name an animal that lives underwater and has eight legs.', ['octopus', 'swan', 'eagle'], 0], ['“Some people eat insects.” in the passive:', ['Insects are eaten by some people.', 'Insects eat some people.', 'Some people are eaten by insects.'], 0], ['What did Oli imagine in the park?', ['a dinosaur and a tiger', 'a camel and an eagle', 'a shark'], 0]], page=21, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })


CHANT2 = ['What happened? What happened to you? I burned my hand. Can you help me, please? (Oh, yes!)', 'Go to the pharmacy and buy some medicine. Put on a bandage, too.', 'Don’t forget to wash with soap and water. It’ll be as good as new! Yes, it’ll be as good as new!', 'What happened? What happened to you? I cut my finger and it’s really sore! (Ouch!)', 'What happened? What happened to you? I fell over and I hurt my knee! (Oh, no!)', 'What happened? What happened to you? I hurt my toe, I think it might be broken! (What?)']


def U2():
    return unit(2, 22, 136, UT[2], CAST, {
        'a': dict(learn=[
            track('2.1', 'Listen, point, and write the names.', 'استمعْ وأشِرْ واكتبِ الأسماء', 22),
            track('2.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 22),
            words(V['2a'], page=22, h='Vocabulary', ar='مفرداتُ الدرس'),
            track('2.3', 'Listen and read. Circle the body parts. Underline the problems.', 'استمعْ واقرأْ وأحِطْ أجزاءَ الجسم', 23, CHANT2),
            track('2.4', 'Listen again and chant.', 'استمعْ مرّةً أخرى وأنشِد', 23),
            grammar(['Zero Conditional (general fact): We feel better if we rest well. If we don’t rest well, we get better slowly.', 'First Conditional (specific future): You will need to rest if your arm is broken. If you don’t rest, you won’t get well.'], page=24, note='الشرطيّة الصفريّة: If + مضارع، مضارع (حقائق) · الشرطيّة الأولى: If + مضارع، will + فعل (نتيجة مستقبليّة)'),
        ], practice=[
            mcq([['We use ___ to express a condition.', ['if', 'will', 'facts'], 0], ['We use a present action to express ___.', ['facts', 'if', 'will'], 0], ['We use ___ to express future actions.', ['will', 'if', 'facts'], 0]], page=24, h='Read and complete.', ar='اقرأْ وأكمل'),
            blank([['If we', 'exercise,', 'do', ['do', 'will do', 'does']], ['we', 'a healthier life.', 'live', ['live', 'lives', 'living']], ['If I', 'another piece of candy,', 'eat', ['eat', 'will eat', 'eats']], ['', 'sick?', 'will I feel', ['will I feel', 'I feel', 'do I feel']], ['You', 'your exams', 'will pass', ['will pass', 'pass', 'passed']], ['if you', 'hard.', 'study', ['study', 'will study', 'studies']], ['I', 'to school', 'won’t go', ['won’t go', 'don’t go', 'not go']], ['if my arm', 'broken.', 'is', ['is', 'will be', 'are']]], page=25, h='Fill in the blanks.', ar='أكملْ بالكلماتِ من الصندوق'),
        ]),
        'b': dict(learn=[track('2.5', 'Read, listen, and check or cross.', 'اقرأْ واستمعْ وضعْ ✓ أو ✗', 26)], practice=[
            tf([['Fahad is making eggs in the kitchen.', False, 'He is making pancakes.'], ['Omar is helping Fahad.', True], ['Omar is Fahad’s cousin.', False, 'Omar is his brother.'], ['Fahad and Omar add spices to their pancake mix.', True], ['Fahad’s dad isn’t hungry.', False, '“I’m hungry!” said Dad.'], ['Fahad and Omar eat all the pancakes.', False, 'They have to leave for the football match.']], page=26, h='Read, listen, and check or cross.', ar='صحيحة أم خطأ؟'),
            mcq([['Why did they add fruit and nuts?', ['to give them energy', 'to make it sweet only', 'because Mom asked'], 0], ['Where were they going later?', ['to a football match', 'to school', 'to the pharmacy'], 0], ['What did Mom say at the end?', ['They need to get up earlier.', 'They can stay home.', 'The pancakes are bad.'], 0]], page=26, h='Read and answer.', ar='أجِبْ من القصة'),
        ]),
        'c': dict(learn=[
            track('2.6', 'Listen and choose the correct option.', 'استمعْ واخترِ الإجابةَ الصحيحة', 27),
            dialog([['A', 'What will happen if you only eat vegetables?'], ['B', 'If I only eat vegetables, I think I will grow up big and strong.'], ['A', 'I don’t think so. If you don’t eat …']], page=27, h='Use the topics to have a conversation.', ar='تحاورْ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('2.7', 'Look and listen. Check what is there and cross what is not.', 'انظرْ واستمعْ وحدِّدِ الموجودَ وغيرَ الموجود', 28),
            track('2.8', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 28),
            words(V['2d'][:12], page=28, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['Countable nouns: a few olives, a few strawberries, a few bananas, a few eggs', 'Not countable nouns: a little salt, a little jam, a little cereal, a little milk'], page=29, note='a few مع الأسماءِ المعدودة، وa little مع غيرِ المعدودة'),
        ], practice=[
            sort(['A few … (countable)', 'A little … (not countable)'], [['olives', 0], ['strawberries', 0], ['bananas', 0], ['eggs', 0], ['salt', 1], ['jam', 1], ['cereal', 1], ['milk', 1]], page=29, h='Read the chart.', ar='a few أم a little؟'),
            mcq([['We use ___ when we describe a small number of something.', ['a few', 'a little'], 0], ['We use ___ for a small quantity of something you can’t count.', ['a little', 'a few'], 0]], page=29, h='Read and complete the sentences.', ar='اقرأْ وأكمل'),
        ]),
        'e': dict(learn=[], practice=[
            mcq([['Choose a title.', ['Our Food Adventure', 'Aisha’s Favorite Food', 'The Worst Restaurants'], 0], ['What does the writer describe in the text?', ['different food experiences around the world', 'how to cook soup', 'a trip to the zoo'], 0], ['What did they eat with the fried dough snacks?', ['a warm chocolate sauce', 'honey', 'olives'], 0], ['Which food didn’t the writer like?', ['the soup with a little meat and a few olives', 'the strawberries', 'the fried dough snacks'], 0], ['What did the writer think of the strawberries?', ['They were delicious.', 'They were too sour.', 'They were too expensive.'], 0]], page=30, h='Read the text and answer.', ar='اقرأْ وأجِب'),
            sort(['vegetable', 'help', 'wait', 'write'], [['vegetation', 0], ['vegetarian', 0], ['helped', 1], ['helping', 1], ['helpful', 1], ['waiting', 2], ['waited', 2], ['waiter', 2], ['writing', 3], ['writer', 3]], page=31, h='Read and complete.', ar='صنِّفِ الكلماتِ حسبَ أصلِها'),
            write(prompt='Write a blog post about your experiences with food.', ideas=['When I went to', 'It tasted like', 'I liked it because', 'If you want to try'], page=31, h='My Food Experiences', ar='اكتبْ تدوينةً عن تجاربِك مع الطعام'),
        ]),
        'f': dict(learn=[
            text('<p>أطباقٌ من حولِ العالم: الصين (Peking Duck)، والهند (khichdi)، وتايلاند (Pad Thai)، واليابان (sushi)، وإيطاليا، وفرنسا، والمغرب (couscous)، والمكسيك — والسعوديةُ تنتجُ أكثرَ من ١٫٥ مليون طنٍّ من التمورِ سنويًّا.</p>', h='Integrated Learning: Social Studies', ar='التعلّمُ المتكامل', page=32),
        ], practice=[
            mcq([['What is a popular dish in China?', ['Peking Duck', 'sushi', 'couscous'], 0], ['Which country uses fish sauce?', ['Thailand', 'France', 'Mexico'], 0], ['Which country grows a lot of dates?', ['Saudi Arabia', 'Japan', 'Italy'], 0], ['Which countries commonly use cheese?', ['Italy and France', 'China and Japan', 'India and Thailand'], 0]], page=32, h='Look and read. Answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['What extra ingredients did Fahad and Omar put in their pancakes?', ['fruit, nuts, and spices', 'olives and salt', 'jam and cereal'], 0], ['Name two things you can buy at a pharmacy.', ['medicine and bandages', 'pizza and bread', 'forks and spoons'], 0], ['I like to eat a little cereal with a little milk and a ___ strawberries.', ['few', 'little'], 0], ['Name three items you use to eat food.', ['fork, spoon, knife', 'knee, toe, elbow', 'salt, jam, milk'], 0]], page=33, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })


POEM3 = ['Who wants to be a musician? Who wants to play at a festival or concert hall?', 'This is your invitation, join now, one and all!', 'Do you want to learn to play the drums? Do you want to learn to play the violin?', 'Learn with us to play your favorite tune, or join the band at school and play real soon!', 'Who wants to play at a festival or concert hall? This is your invitation, join now, one and all!', 'Play your favorite tune!']


def U3():
    return unit(3, 34, 148, UT[3], CAST, {
        'a': dict(learn=[
            track('3.1', 'Listen, point, and write the names.', 'استمعْ وأشِرْ واكتبِ الأسماء', 34),
            track('3.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 34),
            words(V['3a'], page=34, h='Vocabulary', ar='مفرداتُ الدرس'),
            read('Play Your Favorite Tune!', POEM3, page=35, h='Read the poem. Circle the words about music.', ar='اقرأِ القصيدة'),
            xtrack('SB-35-5', 'Student’s Book · p. 35 Ex. 5', 'Read the poem again. (Listen again and sing.)', 'استمعْ إلى القصيدةِ مُنشَدةً', 35),
            grammar(['How long have you played the drums? — I have played the drums for two years.', 'How long has she liked music? — She has liked music since February.'], page=36, note='المضارعُ التامّ: have/has + التصريف الثالث · for مع المدّة، وsince مع بدايةِ الحدث'),
        ], practice=[
            tf([['Jenny started drum lessons six years ago.', True], ['Jenny doesn’t play the drums now.', False, 'She still plays: “I have taken lessons for six years.”'], ['Emily liked music as a baby.', True], ['Emily likes music now.', True]], page=36, h='Read and check or cross.', ar='صحيحة أم خطأ؟'),
            mcq([['We use How long to ask about the ___ of an activity.', ['length of time', 'finish time'], 0], ['The sentences talk about an activity in ___.', ['the past and present', 'the past only', 'the future'], 0], ['We use ___ with an amount of time.', ['for', 'since'], 0], ['We use ___ with the time the activity started.', ['since', 'for'], 0]], page=36, h='Read and choose the correct option.', ar='اقرأْ واخترْ'),
            blank([['How long', 'you had violin lessons with Miss Jones?', 'have', ['have', 'has', 'for']], ['I have taken lessons', 'January — not very long!', 'since', ['since', 'for', 'have']], ['How long', 'Miss Jones taught violin?', 'has', ['has', 'have', 'since']], ['She has taught violin', 'three years,', 'for', ['for', 'since', 'has']], ['but', 'a drum teacher since 2010!', 'she’s been', ['she’s been', 'I’ve known', 'taught']], ['Wow!', 'her for five years.', 'I’ve known', ['I’ve known', 'she’s been', 'Since']], ['', 'last week!', 'Since', ['Since', 'For', 'Have']]], page=37, h='Read and complete.', ar='أكملْ بالكلماتِ من الصندوق'),
        ]),
        'b': dict(learn=[
            track('3.3', 'Read and listen. Then check or cross.', 'اقرأْ واستمعْ ثم ضعْ ✓ أو ✗', 38),
        ], practice=[
            tf([['Victor recently started playing the violin.', False, 'He has played since he was three years old.'], ['He has been to four music festivals.', True], ['Victor’s friends have the same interests as he does.', False, 'His classmates don’t listen to classical music.'], ['Victor’s violin speaks to him.', True], ['This is a new violin.', False, 'He has had it for ten years.'], ['People like the sound of the violin singing.', True], ['Victor becomes famous.', True], ['Victor continues to speak to his violin years later.', False, 'The face never appears again.']], page=38, h='Read and listen. Then check or cross.', ar='صحيحة أم خطأ؟'),
        ]),
        'c': dict(learn=[
            track('3.4', 'Listen and check. Then choose the correct option.', 'استمعْ وتحقّقْ ثم اخترِ الإجابة', 39),
            dialog([['A', 'Are your interests the same as two years ago?'], ['B', 'No. Before I liked … but now I prefer …'], ['A', 'How long have you …?']], page=39, h='Use the information to role play a conversation.', ar='مثِّلِ الحوارَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('3.5', 'Look, listen, and write the family members.', 'انظرْ واستمعْ واكتبْ أفرادَ العائلة', 40),
            track('3.6', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 40),
            words(V['3d'], page=40, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['I have visited the pyramids every summer for ten years. (routine started in the past)', 'I just returned from a trip this morning! (very recent finished action)', 'I have never been there. (action never started)'], page=41),
        ], practice=[
            mcq([['Zoey ___ visits the pyramids.', ['regularly', 'never'], 0], ['She will probably ___ visiting them.', ['continue', 'stop'], 0], ['She returned ___.', ['recently', 'a long time ago'], 0], ['Lily ___ visits the pyramids.', ['never', 'often'], 0]], page=41, h='Read and choose the correct option.', ar='اقرأْ واخترْ'),
            mcq([['We use ___ to describe unfinished actions or routines started in the past.', ['have', 'just', 'have never'], 0], ['We use ___ to describe very recent finished actions.', ['just', 'have never', 'have'], 0], ['We use ___ to describe actions never started.', ['have never', 'just', 'have'], 0]], page=41, h='Read and complete.', ar='اقرأْ وأكمل'),
            blank([['Hey! Olivia', 'me you have a stamp collection!', 'just told', ['just told', 'never told', 'tells']], ['Yeah! I', '33 stamps so far.', 'have collected', ['have collected', 'collect', 'am collecting']], ['I', 'them. Can I see?', 'have never seen', ['have never seen', 'just see', 'never saw them']], ['Oh, wow! Yeah, Olivia', 'me a picture of that one a few times before.', 'has shown', ['has shown', 'show', 'is showing']]], page=41, h='Read and write the verbs in the correct form.', ar='اكتبِ الفعلَ بالصيغةِ الصحيحة'),
        ]),
        'e': dict(learn=[], practice=[
            mcq([['What kind of text is it?', ['an e-mail', 'a text message', 'a magazine'], 0], ['Who is it for?', ['a friend', 'a parent', 'a pet'], 0], ['Who is at the beach?', ['Nouf', 'Mona', 'Mona’s mom'], 0], ['What does Nouf collect?', ['stamps', 'coins', 'magazines'], 0], ['Does Mona still collect stamps?', ['No, she is playing more music.', 'Yes, every day.'], 0], ['How long has Mona been in a traditional band?', ['for three weeks', 'for three years', 'since she was a baby'], 0], ['Why does Mona want Nouf to learn to play chess?', ['so they can play together', 'to win a prize', 'because it’s easy'], 0], ['What is attached to the message?', ['the concert invitation and a photo of her new oud', 'a stamp', 'a chess game'], 0]], page=42, h='Read and answer the questions.', ar='اقرأِ الرسالةَ وأجِب'),
            match(['correct', 'invent', 'educate', 'react', 'reflect', 'invite', 'collect'], ['correction', 'invention', 'education', 'reaction', 'reflection', 'invitation', 'collection'], page=43, h='Action → Thing: -ion', ar='الفعلُ والاسمُ المنتهي بـ -ion'),
            write(prompt='Write an e-mail to a friend about changing interests.', ideas=['Before I liked', 'but now I prefer', 'I’ve been interested in', 'I don’t really like'], page=43, h='Write an e-mail.', ar='اكتبْ بريدًا عن اهتماماتِك المتغيّرة'),
        ]),
        'f': dict(learn=[
            text('<p>مهرجانُ الجنادريّة للاحتفاءِ بالثقافةِ السعوديّة (أوّلُ مرّةٍ ١٩٨٥)، والطبولُ الموجودةُ منذ أكثرَ من ٨٠٠٠ سنة، والأهراماتُ (نحو ٢٥٠٠ هرمٍ في العالم)، وعاداتُ الدعواتِ والمناسبات.</p>', h='Integrated Learning: Social Studies', ar='التعلّمُ المتكامل', page=44),
        ], practice=[
            mcq([['When was the first Janadriyah festival celebrated?', ['in 1985', 'in 1995', 'in 2005'], 0], ['How long have drums existed?', ['for more than 8,000 years', 'for 500 years', 'for 100 years'], 0], ['What can you play a drum with?', ['hands, sticks, or feet', 'only a bow', 'only your mouth'], 0], ['Where should you not arrive late to an event?', ['Germany', 'Venezuela', 'Saudi Arabia'], 0], ['What gift can have a special meaning in Saudi Arabia?', ['flowers', 'stamps', 'drums'], 0], ['How long have people been building pyramids?', ['for almost 5,000 years', 'for 8,000 years', 'for 200 years'], 0], ['How many pyramids are there in the world?', ['around 2,500', 'around 250', 'around 25,000'], 0]], page=44, h='Read and answer the questions.', ar='أجِبْ عن الأسئلة'),
            mcq([['How did Victor become famous?', ['His violin sang while he played.', 'He won a prize.', 'He joined a band.'], 0], ['What’s Mona doing instead of collecting stamps now?', ['playing music', 'reading magazines', 'doing puzzles'], 0], ['What instrument has been around for 8,000 years?', ['the drum', 'the violin', 'the oud'], 0], ['Name three genres of music.', ['classical, jazz, traditional', 'chess, puzzles, stamps', 'drums, violin, oud'], 0]], page=45, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })


POEM4 = ['The scientists and astronaut went into space to make a city in a new place.', 'They were traveling by rocket to a place far away when we recorded a video message one day.', 'We sent our message to space for them to see while they were designing the new city.', 'While we were waiting on Earth for their news, they recorded a message and showed us the views.', 'They sent the message to Earth by satellite while we were sleeping in bed at night.', 'The scientists and astronaut went into space to make a city in a new place.']


def U4():
    return unit(4, 46, 160, UT[4], CAST, {
        'a': dict(learn=[
            track('4.1', 'Listen, point, and write the letters.', 'استمعْ وأشِرْ واكتبِ الحروف', 46),
            track('4.2', 'Listen, point, and say.', 'استمعْ وأشِرْ وقُل', 46),
            words(V['4a'], page=46, h='Vocabulary', ar='مفرداتُ الدرس'),
            read('The Trip to Space', POEM4, page=48, h='Read the poem.', ar='اقرأِ القصيدة'),
            xtrack('SB-49-7', 'Student’s Book · p. 49 Ex. 7', 'Read the poem again. Read and act. (Listen to the song again.)', 'استمعْ إلى القصيدةِ مُغنّاةً ثم مثِّلْها', 49),
            grammar(['They watched the video messages when/while … (Simple Past — short action)', 'I was watching TV when the rocket left. (Past Progressive — long action)', 'While we were waiting on Earth for their news, they recorded a message.'], page=48, note='الماضي المستمرّ للحدثِ الطويل، والماضي البسيط للحدثِ القصيرِ الذي قطعَه · while قبلَ الحدثِ الطويلِ فقط'),
        ], practice=[
            tf([['The people made the video message before the scientists started their trip.', False, 'They recorded it while the scientists were traveling.'], ['The scientists recorded a message at the same time as the people waited for news.', True], ['The satellites sent the message, and the people were awake at the same time.', False, 'The people were sleeping in bed at night.']], page=48, h='Read and check or cross.', ar='صحيحة أم خطأ؟'),
            mcq([['What time does the poem describe?', ['past', 'present', 'future'], 0], ['What actions does the poem describe?', ['both short and long actions', 'short actions only', 'long actions only'], 0], ['What do we use to show that the actions happened at the same time?', ['when/while', 'was', 'were'], 0], ['Which word do we only use before a long action?', ['while', 'when'], 0]], page=48, h='Read and choose the correct option.', ar='اقرأْ واخترْ'),
            blank([['Many people', 'the news about the trip to space.', 'saw', ['saw', 'were seeing']], ['When the team', 'in the rocket, the people on Earth were very excited.', 'left', ['left', 'were leaving']], ['While the team', 'in space,', 'was traveling', ['was traveling', 'traveled']], ['a lot of children around the world', 'video messages.', 'were recording', ['were recording', 'recorded']], ['They sent their messages to space when the team', 'on the new planet.', 'arrived', ['arrived', 'was arriving']], ['People on Earth', 'watching the messages.', 'enjoyed', ['enjoyed', 'were enjoying']]], page=49, h='Read and choose the correct option.', ar='اخترِ الماضيَ البسيطَ أو المستمرّ'),
        ]),
        'b': dict(learn=[
            track('4.3', 'Read and listen to check. Then answer the questions.', 'اقرأْ واستمعْ ثم أجِب', 50),
        ], practice=[
            mcq([['Who visited the school?', ['the parents', 'the police', 'a famous singer'], 0], ['What did they speak to the students about?', ['their jobs and how they help the community', 'space food', 'their vacations'], 0], ['What is Sahar’s mom’s profession?', ['a doctor', 'an astronaut', 'a teacher'], 0], ['What is Amal’s mom’s profession?', ['an astronaut', 'a doctor', 'a firefighter'], 0], ['How did Sahar feel?', ['unhappy', 'excited', 'bored'], 0], ['What did the teacher want Sahar to understand?', ['All professions are very important.', 'Doctors are the most important.', 'Astronauts don’t help us.'], 0]], page=50, h='Answer the questions.', ar='أجِبْ عن الأسئلة'),
        ]),
        'c': dict(learn=[
            track('4.4', 'Look at the picture and answer the question. Then listen and check.', 'انظرْ وأجِبْ ثم استمعْ وتحقّق', 51),
            track('4.5', 'Listen again and check or cross.', 'استمعْ مرّةً أخرى وضعْ ✓ أو ✗', 51),
            dialog([['A', 'So what do you do?'], ['B', 'I’m a soda taster. First, you have to …'], ['A', 'Wow! What were you doing when you learned …?']], page=51, h='Use the information to role play a conversation.', ar='مثِّلِ الحوارَ مع زميلِك'),
        ], auto=False),
        'd': dict(learn=[
            track('4.6', 'Look, listen, and discuss the questions.', 'انظرْ واستمعْ وناقشْ', 52),
            track('4.7', 'Listen, number, and say.', 'استمعْ ورقِّمْ وقُل', 52),
            words(V['4d'], page=52, h='Vocabulary', ar='مفرداتُ الدرس'),
            grammar(['The firefighter who/that we saw was friendly. (people)', 'The fire truck which/that was parked outside didn’t move. (things)', 'The police officer that found the rabbit was called Officer Marco.'], page=53, note='جملُ الصلةِ المحدِّدة: who/that للأشخاص، وwhich/that للأشياء — بدون فواصل'),
        ], practice=[
            mcq([['“The firefighter who was in the tree …” There was ___ firefighter in the neighborhood.', ['more than one', 'only one'], 0], ['We ___ the text in green to know who or what the sentence is about.', ['need', 'don’t need'], 0], ['We ___ commas (,) in these sentences.', ['don’t use', 'use'], 0], ['We can’t use which for ___.', ['people', 'things'], 0], ['We can’t use who for ___.', ['things', 'people'], 0]], page=53, h='Read and choose the correct option.', ar='اقرأْ واخترْ'),
            mcq([['The police officer ___ found the rabbit was friendly.', ['who', 'which'], 0], ['The car ___ the rabbit was hiding under is mine.', ['which', 'who'], 0], ['The neighbor ___ lost the rabbit lives next door.', ['who', 'which'], 0], ['The tree ___ was on fire was next to a building.', ['that', 'who'], 0]], page=53, h='Read and write full sentences.', ar='who أم which؟'),
        ]),
        'e': dict(learn=[], practice=[
            mcq([['Choose a title.', ['An Unusual Message', 'An Ordinary Day', 'In Trouble'], 0], ['Rana received a ___.', ['video message', 'phone call'], 0], ['Rana was ___ to hear from her cousin.', ['excited', 'disappointed'], 0], ['Rana thought the message was ___.', ['unusual', 'interesting'], 0], ['The message might be from a ___.', ['stranger', 'friend'], 0], ['Rana’s cousin was ___.', ['confused', 'happy'], 0], ['Rana and her cousin changed their ___.', ['passwords', 'email accounts'], 0]], page=54, h='Read again and choose the correct option.', ar='اقرأْ واخترْ'),
            match(['a message that contains video', 'a word that lets you pass security to an online account', 'a site on the web', 'an attack within a cyber (digital) environment'], ['video message', 'password', 'website', 'cyberattack'], page=55, h='Read and write the words from the text on page 54.', ar='صِلِ التعريفَ بالكلمة'),
            match(['web', 'air', 'cell', 'fire', 'police'], ['site', 'plane', 'phone', 'fighter', 'officer'], page=55, h='Read, match, and make words.', ar='كوِّنْ كلماتٍ مركّبة'),
            write(prompt='Write about your unusual message.', ideas=['While I was', 'The person who sent', 'I felt so'], page=55, h='My Unusual Message', ar='اكتبْ عن رسالةٍ غريبة'),
        ]),
        'f': dict(learn=[
            text('<p>تغيُّرُ الاهتمامِ بالمهن بين التسعينيّات واليوم: الإطفاء ٤:٣، والشرطة ٥:٤، وهندسة الروبوتات ١:٦، ورائد الفضاء ٤:٧.</p>', h='Integrated Learning: Math', ar='التعلّمُ المتكامل', page=56),
        ], practice=[
            blank([['The infographic shows the', 'of people’s preferences for professions.', 'ratio', ['ratio', 'now', 'the 1990s']], ['Both police officer and firefighter were more popular in', '.', 'the 1990s', ['the 1990s', 'now', 'ratio']], ['Being a robotics engineer or an astronaut is more popular', '.', 'now', ['now', 'the 1990s', 'ratio']], ['The biggest difference is the interest in being a', '.', 'robotics engineer', ['robotics engineer', 'firefighter', 'astronaut']]], page=56, h='Look, read, and fill in the blanks.', ar='أكملْ من الرسمِ البياني'),
            mcq([['What is Amal’s mom’s job?', ['astronaut', 'doctor', 'police officer'], 0], ['Why did Rana change her passwords?', ['so she doesn’t get hacked', 'she forgot them', 'her teacher asked her'], 0], ['This is the astronaut ___ flies the new rocket.', ['who', 'which'], 0], ['Which two professions were more popular 30 years ago?', ['police officer and firefighter', 'astronaut and robotics engineer'], 0], ['Write three words with “fire”.', ['firefighter, fire truck, fire station', 'website, airplane, cell phone'], 0]], page=57, h='Unit Review: Play and answer.', ar='مراجعةُ الوحدة'),
        ]),
    })


def VOCAB():
    return [lesson('vocab', 'Vocabulary — Part 1', 'مفرداتُ الفصلِ الأوّل', (112, 112), badge='📚', cast=CAST, learn=[
        text('<p>كلُّ مفرداتِ الوحداتِ من فهرسِ الكتاب (Vocabulary ص ١١٢): اضغطْ أيَّ كلمةٍ لتسمعَ نطقَها.</p>', h='Vocabulary', ar='المفردات', page=112),
        words(V['W'], page=4, h='Welcome!', ar='أهلًا بعودتك'),
        words(V['1a'] + V['1d'], page=10, h='Unit 1 · Living Things', ar='الوحدة الأولى'),
        words(V['2a'] + V['2d'], page=22, h='Unit 2 · Lifestyles', ar='الوحدة الثانية'),
        words(V['3a'] + V['3d'], page=34, h='Unit 3 · Interests', ar='الوحدة الثالثة'),
        words(V['4a'] + V['4d'], page=46, h='Unit 4 · Professions', ar='الوحدة الرابعة'),
    ], auto=False)]


UNITS = [
    dict(n=0, t='Welcome!', ar='أهلًا بعودتك', c='#e0592a', p=[4, 9], items=U0()),
    dict(n=1, t='Living Things', ar='الكائناتُ الحيّة', c='#2f8f4a', p=[10, 21], items=U1()),
    dict(n=2, t='Lifestyles', ar='أنماطُ الحياة', c='#1f7ae0', p=[22, 33], items=U2()),
    dict(n=3, t='Interests', ar='الاهتمامات', c='#8a3ab8', p=[34, 45], items=U3()),
    dict(n=4, t='Professions', ar='المهن', c='#c8102e', p=[46, 57], items=U4()),
    dict(n=0, t='Vocabulary', ar='المفردات', c='#0f8b8d', p=[112, 112], items=VOCAB()),
]
TOC_EXTRA = [
    {'t': 'Workbook — كتاب التمارين', 'items': [['Workbook (الغلاف)', 117], ['Welcome!', 120], ['Unit 1: Living Things', 124], ['Unit 2: Lifestyles', 136], ['Unit 3: Interests', 148], ['Unit 4: Professions', 160]]},
]
