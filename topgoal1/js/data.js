// بيانات الكتاب التفاعلي — Top Goal 1 – الإنجليزي – الفصل الدراسي الأول (مولَّد بـ tools/build.py)
export const BOOK = {"title": "Top Goal 1 – الإنجليزي – الفصل الدراسي الأول", "pages": 117, "w": 1101, "h": 1394, "ltr": true, "creditTop": 43.5, "creditColor": "#1d7f6e"};
export const ORIG = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 116, 117, 121, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175];
export const toPdf = p => { const q = p + 4, i = ORIG.indexOf(q); if (i >= 0) return i + 1; const k = ORIG.findIndex(o => o > q); return k < 0 ? ORIG.length : k + 1; };
export const toPrinted = n => (ORIG[n - 1] || n) - 4;
export const TRACKS = {};
export const MODELS = [];
export const TOC = [
{
"t": "المقدّمة",
"items": [
[
"الغلاف",
-3
],
[
"الفهرس (Contents)",
-1
],
[
"Scope and Sequence",
0
]
]
},
{
"t": "Welcome! — أهلًا بعودتك",
"items": [
[
"Welcome Back! · أهلًا بعودتك",
4,
"ch"
],
[
"Do You Remember? · هل تتذكّر؟",
8,
"ch"
]
]
},
{
"t": "Unit 1: Family Events — مناسباتٌ عائليّة",
"items": [
[
"Vocabulary and Grammar 1 · المفردات والقواعد (١)",
10,
"ch"
],
[
"Story · القصة",
14,
"ch"
],
[
"Listening and Speaking · الاستماع والتحدّث",
15,
"ch"
],
[
"Vocabulary and Grammar 2 · المفردات والقواعد (٢)",
16,
"ch"
],
[
"Reading · Word Work and Writing · القراءة والكتابة",
18,
"ch"
],
[
"Integrated Learning · Unit Review · التعلّم المتكامل ومراجعة الوحدة",
20,
"ch"
]
]
},
{
"t": "Unit 2: Chores — الأعمالُ المنزليّة",
"items": [
[
"Vocabulary and Grammar 1 · المفردات والقواعد (١)",
22,
"ch"
],
[
"Story · القصة",
26,
"ch"
],
[
"Listening and Speaking · الاستماع والتحدّث",
27,
"ch"
],
[
"Vocabulary and Grammar 2 · المفردات والقواعد (٢)",
28,
"ch"
],
[
"Reading · Word Work and Writing · القراءة والكتابة",
30,
"ch"
],
[
"Integrated Learning · Unit Review · التعلّم المتكامل ومراجعة الوحدة",
32,
"ch"
]
]
},
{
"t": "Unit 3: Stories — القصص",
"items": [
[
"Vocabulary and Grammar 1 · المفردات والقواعد (١)",
34,
"ch"
],
[
"Story · القصة",
38,
"ch"
],
[
"Listening and Speaking · الاستماع والتحدّث",
39,
"ch"
],
[
"Vocabulary and Grammar 2 · المفردات والقواعد (٢)",
40,
"ch"
],
[
"Reading · Word Work and Writing · القراءة والكتابة",
42,
"ch"
],
[
"Integrated Learning · Unit Review · التعلّم المتكامل ومراجعة الوحدة",
44,
"ch"
]
]
},
{
"t": "Unit 4: After-School Fun — متعةُ ما بعدَ المدرسة",
"items": [
[
"Vocabulary and Grammar 1 · المفردات والقواعد (١)",
46,
"ch"
],
[
"Story · القصة",
50,
"ch"
],
[
"Listening and Speaking · الاستماع والتحدّث",
51,
"ch"
],
[
"Vocabulary and Grammar 2 · المفردات والقواعد (٢)",
52,
"ch"
],
[
"Reading · Word Work and Writing · القراءة والكتابة",
54,
"ch"
],
[
"Integrated Learning · Unit Review · التعلّم المتكامل ومراجعة الوحدة",
56,
"ch"
]
]
},
{
"t": "Vocabulary — المفردات",
"items": [
[
"Vocabulary — Part 1 · مفرداتُ الفصلِ الأوّل",
112,
"ch"
]
]
},
{
"t": "Workbook — كتاب التمارين",
"items": [
[
"Workbook (الغلاف)",
117
],
[
"Welcome!",
120
],
[
"Unit 1: Family Events",
124
],
[
"Unit 2: Chores",
136
],
[
"Unit 3: Stories",
148
],
[
"Unit 4: After-School Fun",
160
]
]
}
];
export const LESSONS = [
{
"id": "w1",
"title": "Welcome Back!",
"short": "Welcome Back!",
"from": 8,
"to": 11,
"kind": "lesson",
"ch": 0,
"color": "#e0592a"
},
{
"id": "w1",
"title": "Welcome Back!",
"short": "Welcome Back! — Workbook",
"from": 66,
"to": 66,
"kind": "lesson",
"ch": 0,
"color": "#e0592a"
},
{
"id": "w1",
"title": "Welcome Back!",
"short": "Welcome Back! — Workbook",
"from": 67,
"to": 67,
"kind": "lesson",
"ch": 0,
"color": "#e0592a"
},
{
"id": "w2",
"title": "Do You Remember?",
"short": "Do You Remember?",
"from": 12,
"to": 13,
"kind": "lesson",
"ch": 0,
"color": "#e0592a"
},
{
"id": "w2",
"title": "Do You Remember?",
"short": "Do You Remember? — Workbook",
"from": 68,
"to": 68,
"kind": "lesson",
"ch": 0,
"color": "#e0592a"
},
{
"id": "w2",
"title": "Do You Remember?",
"short": "Do You Remember? — Workbook",
"from": 69,
"to": 69,
"kind": "lesson",
"ch": 0,
"color": "#e0592a"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 (Family Events)",
"from": 14,
"to": 17,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 70,
"to": 70,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 71,
"to": 71,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 72,
"to": 72,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 73,
"to": 73,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1b",
"title": "Story",
"short": "Story (Family Events)",
"from": 18,
"to": 18,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1b",
"title": "Story",
"short": "Story — Workbook",
"from": 74,
"to": 74,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1c",
"title": "Listening and Speaking",
"short": "Listening and Speaking (Family Events)",
"from": 19,
"to": 19,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1c",
"title": "Listening and Speaking",
"short": "Listening and Speaking — Workbook",
"from": 75,
"to": 75,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 (Family Events)",
"from": 20,
"to": 21,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 76,
"to": 76,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 77,
"to": 77,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing (Family Events)",
"from": 22,
"to": 23,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 78,
"to": 78,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 79,
"to": 79,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review (Family Events)",
"from": 24,
"to": 25,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 80,
"to": 80,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 81,
"to": 81,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 (Chores)",
"from": 26,
"to": 29,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 82,
"to": 82,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 83,
"to": 83,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 84,
"to": 84,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 85,
"to": 85,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2b",
"title": "Story",
"short": "Story (Chores)",
"from": 30,
"to": 30,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2b",
"title": "Story",
"short": "Story — Workbook",
"from": 86,
"to": 86,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2c",
"title": "Listening and Speaking",
"short": "Listening and Speaking (Chores)",
"from": 31,
"to": 31,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2c",
"title": "Listening and Speaking",
"short": "Listening and Speaking — Workbook",
"from": 87,
"to": 87,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 (Chores)",
"from": 32,
"to": 33,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 88,
"to": 88,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 89,
"to": 89,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing (Chores)",
"from": 34,
"to": 35,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 90,
"to": 90,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 91,
"to": 91,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review (Chores)",
"from": 36,
"to": 37,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 92,
"to": 92,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 93,
"to": 93,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u3a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 (Stories)",
"from": 38,
"to": 41,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 94,
"to": 94,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 95,
"to": 95,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 96,
"to": 96,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 97,
"to": 97,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3b",
"title": "Story",
"short": "Story (Stories)",
"from": 42,
"to": 42,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3b",
"title": "Story",
"short": "Story — Workbook",
"from": 98,
"to": 98,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3c",
"title": "Listening and Speaking",
"short": "Listening and Speaking (Stories)",
"from": 43,
"to": 43,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3c",
"title": "Listening and Speaking",
"short": "Listening and Speaking — Workbook",
"from": 99,
"to": 99,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 (Stories)",
"from": 44,
"to": 45,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 100,
"to": 100,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 101,
"to": 101,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing (Stories)",
"from": 46,
"to": 47,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 102,
"to": 102,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 103,
"to": 103,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review (Stories)",
"from": 48,
"to": 49,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 104,
"to": 104,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 105,
"to": 105,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u4a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 (After-School Fun)",
"from": 50,
"to": 53,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 106,
"to": 106,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 107,
"to": 107,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 108,
"to": 108,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 109,
"to": 109,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4b",
"title": "Story",
"short": "Story (After-School Fun)",
"from": 54,
"to": 54,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4b",
"title": "Story",
"short": "Story — Workbook",
"from": 110,
"to": 110,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4c",
"title": "Listening and Speaking",
"short": "Listening and Speaking (After-School Fun)",
"from": 55,
"to": 55,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4c",
"title": "Listening and Speaking",
"short": "Listening and Speaking — Workbook",
"from": 111,
"to": 111,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 (After-School Fun)",
"from": 56,
"to": 57,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 112,
"to": 112,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 113,
"to": 113,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing (After-School Fun)",
"from": 58,
"to": 59,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 114,
"to": 114,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 115,
"to": 115,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review (After-School Fun)",
"from": 60,
"to": 61,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 116,
"to": 116,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 117,
"to": 117,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "vocab",
"title": "Vocabulary — Part 1",
"short": "Vocabulary — Part 1",
"from": 62,
"to": 63,
"kind": "lesson",
"ch": 0,
"color": "#0f8b8d"
}
];
