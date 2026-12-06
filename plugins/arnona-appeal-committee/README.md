# arnona-appeal-committee

כלים לחברי ועדות ערר לארנונה ולמי שכותב עבורן. | Tools for municipal tax (arnona) appeal committee members and their staff.

[עברית](#עברית) | [English](#english) | [חזרה לכל הפלאגאינים / All plugins](../../README.md)

---

<div dir="rtl">

## עברית

### מה הפלאגאין עושה

| סקיל | מה הוא עושה |
|---|---|
| `open-arnona-case` | פתיחת תיק ערר: תבנית תיקיות, כרטיס תיק ויומן גישה, ובדיקת ניגוד עניינים. |
| `organize-arnona-folder` | ארגון תיקיית ערר: זיהוי מסמכים לפי תוכן, OCR, פיצול נספחים ומיון. |
| `extract-arnona-claims` | חילוץ עובדות, טענות וסעדים מכתבי הטענות. |
| `check-arnona-order` | בדיקת החיוב מול צו הארנונה של שנת החיוב. |
| `arnona-interim-decision` | החלטות ביניים: מועדים, ראיות, סיור, בקשות. |
| `write-arnona-decision` | החלטה סופית תמציתית על שלד אחיד, ב-DOCX. |

הסקיילים לא יודעים דבר על המשרד שלכם עד שבונים **פרופיל משרד**. את הפרופיל בונה הסקיל `cold-start-interview` שבפלאגאין `law-office-profile`, בראיון של כעשר דקות. הסקיילים קוראים ממנו את שם המשרד, החתימה, תחומי העיסוק, מערכת ניהול התיקים, הנתיבים, הקונקטורים והסגנון, ואינם ממציאים ערך שלא נמסר.

### מה צריך לפני ההתקנה

- הפלאגאין `legal-drafting` (מותקן אוטומטית כתלות).
- Python 3, ול-OCR Tesseract עם עברית.
- צו הארנונה של שנת החיוב בתיקיית הפרויקט.

### התקנה

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install arnona-appeal-committee@marcus-law-public
```

### מדריך מלא: Windows עם אפליקציית Claude Desktop

1. פתחו את אפליקציית Claude, ואז **Settings** (מהתפריט שליד השם, בפינה השמאלית התחתונה) ← **Plugins** ← **Add marketplace**, והזינו `PointStarIL/marcus-law-public-plugins`.
2. התקינו קודם את **law-office-profile**, ואחריו את **arnona-appeal-committee**.
3. אם הפלאגאין משתמש בסקריפטים, התקינו את חבילות Python בפקודה אחת ב-PowerShell:

   ```powershell
   py -m pip install python-docx pymupdf pytesseract pillow
   ```
4. אם אין Python במחשב: ב-PowerShell `winget install Python.Python.3.12`, סגרו ופתחו מחדש את PowerShell, ובדקו `py --version`.
5. פתחו משימה חדשה (Cowork) או סשן מקומי בלשונית **Code**, וחברו את תיקיית העבודה של המשרד.
6. כתבו ל-Claude **"הגדרה ראשונית"**. בסוף הראיון הפרופיל נשמר בשורש התיקייה (`law-office-profile.md`).
7. מכאן עובדים כרגיל.

### שימוש

כתבו למשל: "התקבל ערר חדש", "תבדוק מול צו הארנונה" או "תכתוב את ההחלטה".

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
/plugin uninstall arnona-appeal-committee@marcus-law-public
```

</div>

---

## English

### What it does

| Skill | What it does |
|---|---|
| `open-arnona-case` | Opens a new appeal case. |
| `organize-arnona-folder` | Organizes the case folder. |
| `extract-arnona-claims` | Extracts facts, claims and remedies. |
| `check-arnona-order` | Checks the charge against the arnona order. |
| `arnona-interim-decision` | Interim decisions. |
| `write-arnona-decision` | Concise final decision. |

The skills know nothing about your firm until you build an **office profile** with `cold-start-interview` (plugin `law-office-profile`). They read your firm name, signature, practice areas, case-management system, paths, connectors and style from it, and never invent a missing value. The skills themselves are written in Hebrew.

### Prerequisites

- legal-drafting (dependency).
- Python 3; Tesseract with Hebrew.
- The arnona order for the tax year in the project folder.

### Install

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install arnona-appeal-committee@marcus-law-public
```

### Full walkthrough: Windows with the Claude Desktop app

1. In the Claude app open **Settings** → **Plugins** → **Add marketplace** and enter `PointStarIL/marcus-law-public-plugins`.
2. Install **law-office-profile** first, then **arnona-appeal-committee**.
3. Install the Python packages: `py -m pip install python-docx pymupdf pytesseract pillow`.
4. No Python? In PowerShell run `winget install Python.Python.3.12`, reopen PowerShell, check `py --version`.
5. Start a Cowork task or a local **Code** session and connect your office working folder.
6. Tell Claude "initial setup". The profile is saved as `law-office-profile.md` in that folder.

### Usage

Ask, for example: "a new appeal arrived".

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
/plugin uninstall arnona-appeal-committee@marcus-law-public
```

## License

MIT. See the repository [LICENSE](../../LICENSE).
