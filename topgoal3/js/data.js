// بيانات الكتاب التفاعلي — Top Goal 3 – الإنجليزي – الفصل الدراسي الأول (مولَّد بـ tools/build.py)
export const BOOK = {"title": "Top Goal 3 – الإنجليزي – الفصل الدراسي الأول", "pages": 117, "w": 1101, "h": 1395, "ltr": true, "creditTop": 43.5, "creditColor": "#6a2c91"};
export const ORIG = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 116, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175];
export const toPdf = p => { const q = p + 4, i = ORIG.indexOf(q); if (i >= 0) return i + 1; const k = ORIG.findIndex(o => o > q); return k < 0 ? ORIG.length : k + 1; };
export const toPrinted = n => (ORIG[n - 1] || n) - 4;
export const TRACKS = {"9": [[52.92, 53.49, "SB-W.3", "Student's Book \u00b7 Track W.3"], [52.92, 8.69, "SB-W.2", "Student's Book \u00b7 Track W.2"], [85.0, 53.49, "SB-W.3k", "Karaoke \u00b7 Track W.3"]], "10": [[14.5, 7.79, "SB-W.4", "Student's Book \u00b7 Track W.4"], [14.41, 66.53, "SB-W.5", "Student's Book \u00b7 Track W.5"]], "14": [[15.59, 22.39, "SB-1.1", "Student's Book \u00b7 Track 1.1"], [15.59, 24.72, "SB-1.2", "Student's Book \u00b7 Track 1.2"]], "15": [[23.81, 55.48, "SB-1.3", "Student's Book \u00b7 Track 1.3"], [23.36, 76.27, "SB-1.4", "Student's Book \u00b7 Track 1.4"]], "18": [[14.04, 18.73, "SB-1.5", "Student's Book \u00b7 Track 1.5"]], "19": [[14.11, 14.0, "SB-1.6", "Student's Book \u00b7 Track 1.6"]], "20": [[14.02, 11.05, "SB-1.7", "Student's Book \u00b7 Track 1.7"], [14.02, 68.54, "SB-1.8", "Student's Book \u00b7 Track 1.8"]], "26": [[17.71, 22.39, "SB-2.1", "Student's Book \u00b7 Track 2.1"], [61.36, 22.39, "SB-2.2", "Student's Book \u00b7 Track 2.2"]], "27": [[23.82, 61.57, "SB-2.3", "Student's Book \u00b7 Track 2.3"], [23.82, 81.68, "SB-2.4", "Student's Book \u00b7 Track 2.4"]], "30": [[13.94, 71.46, "SB-2.5", "Student's Book \u00b7 Track 2.5"]], "31": [[14.14, 20.82, "SB-2.6", "Student's Book \u00b7 Track 2.6"]], "32": [[14.02, 11.05, "SB-2.7", "Student's Book \u00b7 Track 2.7"], [14.04, 58.87, "SB-2.8", "Student's Book \u00b7 Track 2.8"]], "38": [[17.71, 22.13, "SB-3.1", "Student's Book \u00b7 Track 3.1"], [61.36, 22.13, "SB-3.2", "Student's Book \u00b7 Track 3.2"]], "42": [[13.96, 18.33, "SB-3.3", "Student's Book \u00b7 Track 3.3"]], "43": [[14.03, 51.32, "SB-3.4", "Student's Book \u00b7 Track 3.4"]], "44": [[14.02, 11.05, "SB-3.5", "Student's Book \u00b7 Track 3.5"], [14.18, 61.17, "SB-3.6", "Student's Book \u00b7 Track 3.6"]], "50": [[17.71, 21.77, "SB-4.1", "Student's Book \u00b7 Track 4.1"], [59.13, 21.77, "SB-4.2", "Student's Book \u00b7 Track 4.2"]], "54": [[14.02, 58.99, "SB-4.3", "Student's Book \u00b7 Track 4.3"]], "55": [[14.05, 11.13, "SB-4.4", "Student's Book \u00b7 Track 4.4"], [14.04, 47.84, "SB-4.5", "Student's Book \u00b7 Track 4.5"]], "56": [[14.16, 11.05, "SB-4.6", "Student's Book \u00b7 Track 4.6"], [14.16, 56.7, "SB-4.7", "Student's Book \u00b7 Track 4.7"]], "66": [[14.02, 18.26, "WB-W.2", "Workbook \u00b7 Track W.2"]], "75": [[14.13, 10.89, "WB-1.1", "Workbook \u00b7 Track 1.1"], [14.02, 73.91, "WB-1.2", "Workbook \u00b7 Track 1.2"]], "80": [[14.02, 11.49, "WB-1.3", "Workbook \u00b7 Track 1.3"]], "81": [[14.13, 10.71, "WB-1.4", "Workbook \u00b7 Track 1.4"]], "82": [[14.02, 61.33, "WB-2.1", "Workbook \u00b7 Track 2.1"]], "87": [[14.13, 11.37, "WB-2.2", "Workbook \u00b7 Track 2.2"], [14.02, 71.26, "WB-2.3", "Workbook \u00b7 Track 2.3"]], "92": [[14.02, 10.5, "WB-2.4", "Workbook \u00b7 Track 2.4"]], "93": [[14.13, 10.7, "WB-2.5", "Workbook \u00b7 Track 2.5"]], "99": [[14.13, 10.87, "WB-3.1", "Workbook \u00b7 Track 3.1"], [14.02, 61.42, "WB-3.2", "Workbook \u00b7 Track 3.2"]], "107": [[14.02, 11.37, "WB-4.1", "Workbook \u00b7 Track 4.1"]], "111": [[14.02, 19.08, "WB-4.2", "Workbook \u00b7 Track 4.2"]], "39": [[16.5, 80.8, "SB-35-5", "Student's Book \u00b7 p. 35 Ex. 5 \u2014 Listen again and sing"]], "53": [[7.0, 86.0, "SB-49-7", "Student's Book \u00b7 p. 49 Ex. 7 \u2014 Listen to the song again"]], "104": [[5.6, 10.3, "WB-3.3", "Workbook \u00b7 Track 3.3"]], "116": [[5.6, 10.3, "WB-4.3", "Workbook \u00b7 Track 4.3"]]};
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
"t": "Unit 1: Living Things — الكائناتُ الحيّة",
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
"t": "Unit 2: Lifestyles — أنماطُ الحياة",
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
"t": "Unit 3: Interests — الاهتمامات",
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
"t": "Unit 4: Professions — المهن",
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
"Unit 1: Living Things",
124
],
[
"Unit 2: Lifestyles",
136
],
[
"Unit 3: Interests",
148
],
[
"Unit 4: Professions",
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
"short": "Vocabulary and Grammar 1 (Living Things)",
"from": 14,
"to": 17,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 70,
"to": 70,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 71,
"to": 71,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 72,
"to": 72,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 73,
"to": 73,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1b",
"title": "Story",
"short": "Story (Living Things)",
"from": 18,
"to": 18,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1b",
"title": "Story",
"short": "Story — Workbook",
"from": 74,
"to": 74,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1c",
"title": "Listening and Speaking",
"short": "Listening and Speaking (Living Things)",
"from": 19,
"to": 19,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1c",
"title": "Listening and Speaking",
"short": "Listening and Speaking — Workbook",
"from": 75,
"to": 75,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 (Living Things)",
"from": 20,
"to": 21,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 76,
"to": 76,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 77,
"to": 77,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing (Living Things)",
"from": 22,
"to": 23,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 78,
"to": 78,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 79,
"to": 79,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review (Living Things)",
"from": 24,
"to": 25,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 80,
"to": 80,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 81,
"to": 81,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 (Lifestyles)",
"from": 26,
"to": 29,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 82,
"to": 82,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 83,
"to": 83,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 84,
"to": 84,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 — Workbook",
"from": 85,
"to": 85,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2b",
"title": "Story",
"short": "Story (Lifestyles)",
"from": 30,
"to": 30,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2b",
"title": "Story",
"short": "Story — Workbook",
"from": 86,
"to": 86,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2c",
"title": "Listening and Speaking",
"short": "Listening and Speaking (Lifestyles)",
"from": 31,
"to": 31,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2c",
"title": "Listening and Speaking",
"short": "Listening and Speaking — Workbook",
"from": 87,
"to": 87,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 (Lifestyles)",
"from": 32,
"to": 33,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 88,
"to": 88,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2d",
"title": "Vocabulary and Grammar 2",
"short": "Vocabulary and Grammar 2 — Workbook",
"from": 89,
"to": 89,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing (Lifestyles)",
"from": 34,
"to": 35,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 90,
"to": 90,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2e",
"title": "Reading · Word Work and Writing",
"short": "Reading · Word Work and Writing — Workbook",
"from": 91,
"to": 91,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review (Lifestyles)",
"from": 36,
"to": 37,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 92,
"to": 92,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2f",
"title": "Integrated Learning · Unit Review",
"short": "Integrated Learning · Unit Review — Workbook",
"from": 93,
"to": 93,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u3a",
"title": "Vocabulary and Grammar 1",
"short": "Vocabulary and Grammar 1 (Interests)",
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
"short": "Story (Interests)",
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
"short": "Listening and Speaking (Interests)",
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
"short": "Vocabulary and Grammar 2 (Interests)",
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
"short": "Reading · Word Work and Writing (Interests)",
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
"short": "Integrated Learning · Unit Review (Interests)",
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
"short": "Vocabulary and Grammar 1 (Professions)",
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
"short": "Story (Professions)",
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
"short": "Listening and Speaking (Professions)",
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
"short": "Vocabulary and Grammar 2 (Professions)",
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
"short": "Reading · Word Work and Writing (Professions)",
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
"short": "Integrated Learning · Unit Review (Professions)",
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
"to": 62,
"kind": "lesson",
"ch": 0,
"color": "#0f8b8d"
}
];
