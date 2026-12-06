# planning-appeal-committee

כלים לחברי ועדות ערר לתכנון ובנייה ולמי שכותב עבורן. | Tools for planning and building appeal committee members and their staff.

[עברית](#עברית) | [English](#english) | [חזרה לכל הפלאגאינים / All plugins](../../README.md)

---

<div dir="rtl">

## עברית

### מה הפלאגאין עושה

| סקיל | מה הוא עושה |
|---|---|
| `organize-appeal-folder` | ארגון תיק ערר: זיהוי מסמכים, OCR, שינוי שמות, פיצול נספחים ומסמך סיכום. |
| `extract-appeal-claims` | חילוץ טענות, עובדות ונתונים מכתבי הטענות, ללימוד התיק או לפרקי ההחלטה. |
| `trace-plan-provision` | מעקב אחר הוראה תכנונית לאורך התכניות עד הלשון שחלה במועד הקובע. |
| `write-appeal-decision` | ניסוח והשלמה של פרק הדיון וההכרעה, ב-DOCX עם RTL מלא. |
| `decision-structure-template` | השלד של פרק הדיון וההכרעה בעררי רישוי. |
| `reorder-decision-sections` | סידור מחדש של סעיפי ההכרעה בלי לשנות תוכן. |
| `verify-decision-unchanged` | בדיקה שאחרי סידור לא אבדה פסקה ולא נוסף תוכן. |
| `review-decision-draft` | משוב מבני על טיוטת החלטה, בלי לשכתב. |
| `learn-from-chair-edits` | משווה את הטיוטה לנוסח שחזר מהיו"ר, ובונה קובץ סגנון של היו"ר. |

הסקיילים לא יודעים דבר על המשרד שלכם עד שבונים **פרופיל משרד**. את הפרופיל בונה הסקיל `cold-start-interview` שבפלאגאין `law-office-profile`, בראיון של כעשר דקות. הסקיילים קוראים ממנו את שם המשרד, החתימה, תחומי העיסוק, מערכת ניהול התיקים, הנתיבים, הקונקטורים והסגנון, ואינם ממציאים ערך שלא נמסר.

### מה צריך לפני ההתקנה

- הפלאגאין `legal-drafting` (מותקן אוטומטית כתלות).
- Python 3. ל-OCR: Tesseract עם עברית, ולא חובה מפתח Mistral במשתנה `MISTRAL_API_KEY`.
- בפרופיל המשרד: המחוז והתפקיד בוועדה, ולאחר זמן קובץ סגנון של היו"ר.

### התקנה

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install planning-appeal-committee@marcus-law-public
```

### מדריך מלא: Windows עם אפליקציית Claude Desktop

1. פתחו את אפליקציית Claude, ואז **Settings** (מהתפריט שליד השם, בפינה השמאלית התחתונה) ← **Plugins** ← **Add marketplace**, והזינו `PointStarIL/marcus-law-public-plugins`.
2. התקינו קודם את **law-office-profile**, ואחריו את **planning-appeal-committee**.
3. אם הפלאגאין משתמש בסקריפטים, התקינו את חבילות Python בפקודה אחת ב-PowerShell:

   ```powershell
   py -m pip install python-docx pymupdf pytesseract pillow requests
   ```
4. אם אין Python במחשב: ב-PowerShell `winget install Python.Python.3.12`, סגרו ופתחו מחדש את PowerShell, ובדקו `py --version`.
5. פתחו משימה חדשה (Cowork) או סשן מקומי בלשונית **Code**, וחברו את תיקיית העבודה של המשרד.
6. כתבו ל-Claude **"הגדרה ראשונית"**. בסוף הראיון הפרופיל נשמר בשורש התיקייה (`law-office-profile.md`).
7. מכאן עובדים כרגיל.

### שימוש

כתבו למשל: "ארגן את תיק הערר", "תכין לי את הפרקים שלפני הדיון וההכרעה" או "חזרה ההחלטה מהיו"ר, תשווה לטיוטה".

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
/plugin uninstall planning-appeal-committee@marcus-law-public
```

</div>

---

## English

### What it does

| Skill | What it does |
|---|---|
| `organize-appeal-folder` | Organizes an appeal folder. |
| `extract-appeal-claims` | Extracts claims and facts. |
| `trace-plan-provision` | Traces a planning provision across plans. |
| `write-appeal-decision` | Drafts the discussion and ruling. |
| `decision-structure-template` | Structure of the ruling chapter. |
| `reorder-decision-sections` | Reorders sections without changing content. |
| `verify-decision-unchanged` | Verifies nothing was lost or added. |
| `review-decision-draft` | Structural feedback on a draft. |
| `learn-from-chair-edits` | Learns the chair's style from edits. |

The skills know nothing about your firm until you build an **office profile** with `cold-start-interview` (plugin `law-office-profile`). They read your firm name, signature, practice areas, case-management system, paths, connectors and style from it, and never invent a missing value. The skills themselves are written in Hebrew.

### Prerequisites

- The legal-drafting plugin (installed as a dependency).
- Python 3; Tesseract with Hebrew; optional Mistral key.
- Your committee and role in the office profile.

### Install

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install planning-appeal-committee@marcus-law-public
```

### Full walkthrough: Windows with the Claude Desktop app

1. In the Claude app open **Settings** → **Plugins** → **Add marketplace** and enter `PointStarIL/marcus-law-public-plugins`.
2. Install **law-office-profile** first, then **planning-appeal-committee**.
3. Install the Python packages: `py -m pip install python-docx pymupdf pytesseract pillow requests`.
4. No Python? In PowerShell run `winget install Python.Python.3.12`, reopen PowerShell, check `py --version`.
5. Start a Cowork task or a local **Code** session and connect your office working folder.
6. Tell Claude "initial setup". The profile is saved as `law-office-profile.md` in that folder.

### Usage

Ask, for example: "organize this appeal folder".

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
/plugin uninstall planning-appeal-committee@marcus-law-public
```

## License

MIT. See the repository [LICENSE](../../LICENSE).
