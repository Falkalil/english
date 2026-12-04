// بيانات الكتاب التفاعلي — Top Goal 2 – الإنجليزي – الفصل الدراسي الأول (مولَّد بـ tools/build.py)
export const BOOK = {"title": "Top Goal 2 – الإنجليزي – الفصل الدراسي الأول", "pages": 117, "w": 1101, "h": 1394, "ltr": true, "creditTop": 43.5, "creditColor": "#5b2a7a"};
export const ORIG = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 116, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160, 161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175];
export const toPdf = p => { const q = p + 4, i = ORIG.indexOf(q); if (i >= 0) return i + 1; const k = ORIG.findIndex(o => o > q); return k < 0 ? ORIG.length : k + 1; };
export const toPrinted = n => (ORIG[n - 1] || n) - 4;
export const TRACKS = {"9": [[53.64, 14.09, "SB-W.2", "Student's Book \u00b7 Track W.2"], [53.64, 51.85, "SB-W.3", "Student's Book \u00b7 Track W.3"]], "10": [[14.05, 7.78, "SB-W.4", "Student's Book \u00b7 Track W.4"], [14.05, 55.44, "SB-W.5", "Student's Book \u00b7 Track W.5"], [14.05, 71.16, "SB-W.6", "Student's Book \u00b7 Track W.6"]], "11": [[14.05, 44.97, "SB-W.7", "Student's Book \u00b7 Track W.7"]], "14": [[16.53, 22.32, "SB-1.1", "Student's Book \u00b7 Track 1.1"], [60.2, 22.36, "SB-1.2", "Student's Book \u00b7 Track 1.2"]], "17": [[14.04, 10.49, "SB-1.3", "Student's Book \u00b7 Track 1.3"], [14.04, 38.19, "SB-1.4", "Student's Book \u00b7 Track 1.4"]], "18": [[13.97, 10.95, "SB-1.5", "Student's Book \u00b7 Track 1.5"]], "19": [[14.02, 40.86, "SB-1.6", "Student's Book \u00b7 Track 1.6"]], "20": [[14.02, 11.02, "SB-1.7", "Student's Book \u00b7 Track 1.7"], [14.02, 55.21, "SB-1.8", "Student's Book \u00b7 Track 1.8"]], "26": [[17.73, 22.32, "SB-2.1", "Student's Book \u00b7 Track 2.1"], [61.38, 22.32, "SB-2.2", "Student's Book \u00b7 Track 2.2"]], "27": [[22.94, 52.93, "SB-2.3", "Student's Book \u00b7 Track 2.3"], [22.94, 81.03, "SB-2.4", "Student's Book \u00b7 Track 2.4"]], "30": [[13.97, 58.79, "SB-2.5", "Student's Book \u00b7 Track 2.5"]], "31": [[14.04, 11.06, "SB-2.6", "Student's Book \u00b7 Track 2.6"], [14.04, 33.91, "SB-2.7", "Student's Book \u00b7 Track 2.7"]], "32": [[14.04, 10.97, "SB-2.8", "Student's Book \u00b7 Track 2.8"], [14.22, 54.28, "SB-2.9", "Student's Book \u00b7 Track 2.9"]], "38": [[17.71, 22.32, "SB-3.1", "Student's Book \u00b7 Track 3.1"], [61.38, 22.32, "SB-3.2", "Student's Book \u00b7 Track 3.2"]], "39": [[22.93, 50.64, "SB-3.3", "Student's Book \u00b7 Track 3.3"], [22.93, 84.21, "SB-3.4", "Student's Book \u00b7 Track 3.4"]], "42": [[13.96, 20.94, "SB-3.5", "Student's Book \u00b7 Track 3.5"]], "43": [[14.02, 40.05, "SB-3.6", "Student's Book \u00b7 Track 3.6"]], "44": [[14.02, 10.97, "SB-3.7", "Student's Book \u00b7 Track 3.7"], [14.03, 52.65, "SB-3.8", "Student's Book \u00b7 Track 3.8"]], "48": [[14.03, 52.48, "SB-3.9", "Student's Book \u00b7 Track 3.9"]], "50": [[17.73, 22.32, "SB-4.1", "Student's Book \u00b7 Track 4.1"], [61.38, 22.36, "SB-4.2", "Student's Book \u00b7 Track 4.2"]], "53": [[14.04, 11.3, "SB-4.3", "Student's Book \u00b7 Track 4.3"], [14.04, 38.23, "SB-4.4", "Student's Book \u00b7 Track 4.4"]], "54": [[14.03, 55.61, "SB-4.5", "Student's Book \u00b7 Track 4.5"]], "55": [[14.02, 32.18, "SB-4.6", "Student's Book \u00b7 Track 4.6"]], "56": [[14.02, 11.02, "SB-4.7", "Student's Book \u00b7 Track 4.7"], [14.02, 50.14, "SB-4.8", "Student's Book \u00b7 Track 4.8"]], "66": [[13.86, 17.65, "WB-W.2", "Workbook \u00b7 Track W.2"]], "75": [[14.16, 10.89, "WB-1.1", "Workbook \u00b7 Track 1.1"], [14.16, 18.54, "WB-1.2", "Workbook \u00b7 Track 1.2"]], "80": [[14.04, 10.7, "WB-1.3", "Workbook \u00b7 Track 1.3"]], "81": [[14.16, 56.68, "WB-1.4", "Workbook \u00b7 Track 1.4"]], "87": [[14.04, 11.15, "WB-2.1", "Workbook \u00b7 Track 2.1"], [14.04, 29.38, "WB-2.2", "Workbook \u00b7 Track 2.2"]], "92": [[14.04, 10.7, "WB-2.3", "Workbook \u00b7 Track 2.3"]], "93": [[14.16, 11.13, "WB-2.4", "Workbook \u00b7 Track 2.4"]], "99": [[14.16, 10.71, "WB-3.1", "Workbook \u00b7 Track 3.1"], [14.04, 58.89, "WB-3.2", "Workbook \u00b7 Track 3.2"]], "100": [[14.04, 47.26, "WB-3.3", "Workbook \u00b7 Track 3.3"]], "104": [[14.04, 10.96, "WB-3.4", "Workbook \u00b7 Track 3.4"]], "105": [[14.16, 11.15, "WB-3.5", "Workbook \u00b7 Track 3.5"]], "111": [[14.16, 11.49, "WB-4.1", "Workbook \u00b7 Track 4.1"], [14.16, 27.59, "WB-4.2", "Workbook \u00b7 Track 4.2"]], "116": [[14.04, 11.13, "WB-4.3", "Workbook \u00b7 Track 4.3"]], "117": [[14.04, 11.15, "WB-4.4", "Workbook \u00b7 Track 4.4"]]};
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
"t": "Unit 1: Personal Interests — الاهتمامات الشخصيّة",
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
"t": "Unit 2: House Designs — تصاميمُ المنازل",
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
"t": "Unit 3: Job Paths — المساراتُ المهنيّة",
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
"t": "Unit 4: Glorious Food — طعامٌ رائع",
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
"Unit 1: Personal Interests",
124
],
[
"Unit 2: House Designs",
136
],
[
"Unit 3: Job Paths",
148
],
[
"Unit 4: Glorious Food",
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
"short": "Vocabulary and Grammar 1 (Personal Interests)",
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
"short": "Story (Personal Interests)",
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
"short": "Listening and Speaking (Personal Interests)",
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
"short": "Vocabulary and Grammar 2 (Personal Interests)",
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
"short": "Reading · Word Work and Writing (Personal Interests)",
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
"short": "Integrated Learning · Unit Review (Personal Interests)",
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
"short": "Vocabulary and Grammar 1 (House Designs)",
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
"short": "Story (House Designs)",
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
"short": "Listening and Speaking (House Designs)",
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
"short": "Vocabulary and Grammar 2 (House Designs)",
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
"short": "Reading · Word Work and Writing (House Designs)",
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
"short": "Integrated Learning · Unit Review (House Designs)",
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
"short": "Vocabulary and Grammar 1 (Job Paths)",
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
"short": "Story (Job Paths)",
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
"short": "Listening and Speaking (Job Paths)",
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
"short": "Vocabulary and Grammar 2 (Job Paths)",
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
"short": "Reading · Word Work and Writing (Job Paths)",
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
"short": "Integrated Learning · Unit Review (Job Paths)",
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
"short": "Vocabulary and Grammar 1 (Glorious Food)",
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
"short": "Story (Glorious Food)",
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
"short": "Listening and Speaking (Glorious Food)",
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
"short": "Vocabulary and Grammar 2 (Glorious Food)",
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
"short": "Reading · Word Work and Writing (Glorious Food)",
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
"short": "Integrated Learning · Unit Review (Glorious Food)",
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
