"""أدواتٌ مشتركة لكتابَي Top Goal 1 و2 (الفصل الأول): هيكلُ الوحدة الثابت (١٢ صفحة) + المفردات من فهرس الكتاب."""
from dsl import *

AR_L = {'a': ('Vocabulary and Grammar 1', 'المفردات والقواعد (١)', '📗'), 'b': ('Story', 'القصة', '📖'),
        'c': ('Listening and Speaking', 'الاستماع والتحدّث', '🎧'), 'd': ('Vocabulary and Grammar 2', 'المفردات والقواعد (٢)', '🧩'),
        'e': ('Reading · Word Work and Writing', 'القراءة والكتابة', '✍️'), 'f': ('Integrated Learning · Unit Review', 'التعلّم المتكامل ومراجعة الوحدة', '🏁')}
SPAN = {'a': (0, 3), 'b': (4, 4), 'c': (5, 5), 'd': (6, 7), 'e': (8, 9), 'f': (10, 11)}


def W(spec):
    """'word|عربي|emoji; ...' ← عناصر words"""
    out = []
    for x in spec.strip().split(';'):
        x = x.strip()
        if not x: continue
        w, a, *e = [y.strip() for y in x.split('|')]
        out.append([w, e[0] if e else '', a])
    return out


def unit(n, s, wbs, ut, cast, L, titles=None):
    """n: رقم الوحدة، s: أوّل صفحة مطبوعة، wbs: أوّل صفحة لها في كتاب التمارين، L: {'a': dict(learn=[...], practice=[...]), ...}"""
    items = []
    for k in 'abcdef':
        if k not in L: continue
        t, ar, badge = AR_L[k]
        if titles and k in titles: t = titles[k]
        a, b = SPAN[k]
        d = L[k]
        items.append(lesson(f'u{n}{k}', t, ar, (s + a, s + b), unit_t=ut, badge=badge, cast=cast,
                            wbp=tuple(range(wbs + a, wbs + b + 1)), learn=d.get('learn', []), practice=d.get('practice', []),
                            auto=d.get('auto', True)))
    return items
