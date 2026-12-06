# legal-research

מחקר משפטי בעברית דרך נבו ו-LawMate, עם קריאת טקסט מלא לפני כל ציטוט. | Hebrew legal research through the Nevo and LawMate connectors, reading full text before any citation.

[עברית](#עברית) | [English](#english) | [חזרה לכל הפלאגאינים / All plugins](../../README.md)

---

<div dir="rtl">

## עברית

### מה הפלאגאין עושה

| סקיל | מה הוא עושה |
|---|---|
| `legal-research` | דלת הכניסה לכל מחקר: בחירת מאגר, שאלות מחקר, חיפוש, קריאה ואימות, הצד השני, לוח תוצאות ומסמך מחקר. |
| `nevo-question-distiller` | מזקק שאלות מחקר מדויקות לנבו ממסמכי תיק, אחרי קריאה של כל העמודים. |
| `search-open-law-book` | נוסח מדויק של חוקים ותקנות מספר החוקים הפתוח בוויקיטקסט, עם קישור ותאריך גרסה. |
| `prove-elements` | טבלת יסודות והוכחה: ראיות תומכות וסותרות לכל יסוד, ורשימת חוסרים לפי שלב התיק. |
| `watch-legal-updates` | בודק אם דין שמקודד בקובצי הסקיילים השתנה מאז שנבדק. |

הסקיילים לא יודעים דבר על המשרד שלכם עד שבונים **פרופיל משרד**. את הפרופיל בונה הסקיל `cold-start-interview` שבפלאגאין `law-office-profile`, בראיון של כעשר דקות. הסקיילים קוראים ממנו את שם המשרד, החתימה, תחומי העיסוק, מערכת ניהול התיקים, הנתיבים, הקונקטורים והסגנון, ואינם ממציאים ערך שלא נמסר.

### מה צריך לפני ההתקנה

- קונקטור **נבו** ו/או **LawMate** מחובר בחשבון Claude (הגדרות ← מחברים).
- Python 3 במחשב (לסקריפטים של OCR, ספר החוקים ולוח התוצאות).
- לא חובה: מפתח Mistral ל-OCR של מסמכים סרוקים, כמשתנה סביבה `MISTRAL_API_KEY`; או Tesseract עם עברית ל-OCR מקומי.

### התקנה

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install legal-research@marcus-law-public
```

### מדריך מלא: Windows עם אפליקציית Claude Desktop

1. פתחו את אפליקציית Claude, ואז **Settings** (מהתפריט שליד השם, בפינה השמאלית התחתונה) ← **Plugins** ← **Add marketplace**, והזינו `PointStarIL/marcus-law-public-plugins`.
2. התקינו קודם את **law-office-profile**, ואחריו את **legal-research**.
3. אם הפלאגאין משתמש בסקריפטים, התקינו את חבילות Python בפקודה אחת ב-PowerShell:

   ```powershell
   py -m pip install pymupdf requests
   ```
4. אם אין Python במחשב: ב-PowerShell `winget install Python.Python.3.12`, סגרו ופתחו מחדש את PowerShell, ובדקו `py --version`.
5. פתחו משימה חדשה (Cowork) או סשן מקומי בלשונית **Code**, וחברו את תיקיית העבודה של המשרד.
6. כתבו ל-Claude **"הגדרה ראשונית"**. בסוף הראיון הפרופיל נשמר בשורש התיקייה (`law-office-profile.md`).
7. מכאן עובדים כרגיל.

### שימוש

כתבו למשל: "מחקר משפטי: האם ועדה רפואית חייבת לנמק הפחתת אחוזים?" או "תביא לי את נוסח סעיף 213 לחוק הביטוח הלאומי".

### פרטיות ואבטחה

- הפלאגאין אינו שולח מידע אלינו. כל שירות חיצוני (נבו, LawMate, Mistral, Google) פועל בחשבון שלכם.
- מפתחות מוזנים רק כמשתני סביבה או דרך מנהל סודות. סקיל לעולם לא מבקש מפתח בשיחה.
- פרופיל המשרד נשמר אצלכם, לא בתיקיית הפלאגאין, ולא נכנס אליו מידע על לקוחות.
- לפני ששולחים חומר לקוח לשירות ענן, בדקו את המדיניות של המשרד (הפלאגאין `legal-privacy`).

### תקלות נפוצות

| מה רואים | מה עושים |
|---|---|
| Claude אומר שאין פרופיל משרד | התקינו את `law-office-profile` וכתבו "הגדרה ראשונית" |
| הסקיל לא נטען | ודאו שהפלאגאין מופעל (Settings ← Plugins), והתחילו שיחה חדשה |
| `py` או `python` לא נמצא | התקינו Python (שלב 4), וסגרו ופתחו את PowerShell |
| קונקטור לא עונה | חברו אותו מחדש בהגדרות ← מחברים, או הריצו "בדיקת חיבורים" (`office-check` בפלאגאין `law-practice`) |

### הסרה

```
/plugin uninstall legal-research@marcus-law-public
```

</div>

---

## English

### What it does

| Skill | What it does |
|---|---|
| `legal-research` | Entry point for all research. |
| `nevo-question-distiller` | Distils precise Nevo questions from case files. |
| `search-open-law-book` | Exact statutory text from the Open Law Book on Hebrew Wikisource. |
| `prove-elements` | Elements-and-proof chart with gaps. |
| `watch-legal-updates` | Checks whether law encoded in the skills has changed. |

The skills know nothing about your firm until you build an **office profile** with `cold-start-interview` (plugin `law-office-profile`). They read your firm name, signature, practice areas, case-management system, paths, connectors and style from it, and never invent a missing value. The skills themselves are written in Hebrew.

### Prerequisites

- The **Nevo** and/or **LawMate** connector in your Claude account.
- Python 3.
- Optional: a Mistral key in `MISTRAL_API_KEY` for OCR, or Tesseract with Hebrew for local OCR.

### Install

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install legal-research@marcus-law-public
```

### Full walkthrough: Windows with the Claude Desktop app

1. In the Claude app open **Settings** → **Plugins** → **Add marketplace** and enter `PointStarIL/marcus-law-public-plugins`.
2. Install **law-office-profile** first, then **legal-research**.
3. Install the Python packages: `py -m pip install pymupdf requests`.
4. No Python? In PowerShell run `winget install Python.Python.3.12`, reopen PowerShell, check `py --version`.
5. Start a Cowork task or a local **Code** session and connect your office working folder.
6. Tell Claude "initial setup". The profile is saved as `law-office-profile.md` in that folder.

### Usage

Ask, for example: "legal research: must a medical board give reasons for reducing a rating?"

### Privacy and security

Nothing is sent to us. Outside services run under your own accounts. Keys live only in environment variables or a secrets manager, never in the chat. The office profile stays with you and holds no client data.

### Troubleshooting

| Symptom | Fix |
|---|---|
| "No office profile" | Install `law-office-profile` and say "initial setup" |
| Skill not loading | Make sure the plugin is enabled and start a new conversation |
| `py` not found | Install Python and reopen PowerShell |

### Uninstall

```
/plugin uninstall legal-research@marcus-law-public
```

## License

MIT. See the repository [LICENSE](../../LICENSE).
