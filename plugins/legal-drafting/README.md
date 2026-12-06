# legal-drafting

מסמכי Word משפטיים בעברית בעיצוב אחיד, עריכה מתקדמת וכריכת נספחים. | Hebrew legal Word documents with consistent formatting, advanced editing and appendix binding.

[עברית](#עברית) | [English](#english) | [חזרה לכל הפלאגאינים / All plugins](../../README.md)

---

<div dir="rtl">

## עברית

### מה הפלאגאין עושה

| סקיל | מה הוא עושה |
|---|---|
| `hebrew-docx-engine` | המנוע המשותף ל-DOCX עברי: RTL, David, מספור בארבע רמות, סגנונות ותבנית. |
| `edit-legal-docx` | מבנה מסמכים משפטיים ועריכה מתקדמת: מעקב שינויים, הערות, טבלאות RTL, הערות שוליים. |
| `word-comments` | הערות Word אמיתיות בעברית, וצילומים ממסמכים בתוך החלטה בשיטה אחידה. |
| `clone-case-document` | משכפל מסמך שהמשרד כבר הפיק ומחליף טקסט בלי לגעת בעיצוב. |
| `build-appendix-pdf` | מספור, כריכה ואימות הפניות לנספחים, ל-PDF מוכן להגשה. |
| `labor-demand-letter` | טיוטת מכתב דרישה בדיני עבודה, עם בדיקת סיכוני הודאה. |
| `pre-send-check` | בדיקה אחרונה לפני שליחה: שרידי לקוח אחר, תאריכים, מספרים ומקף ארוך. |

הסקיילים לא יודעים דבר על המשרד שלכם עד שבונים **פרופיל משרד**. את הפרופיל בונה הסקיל `cold-start-interview` שבפלאגאין `law-office-profile`, בראיון של כעשר דקות. הסקיילים קוראים ממנו את שם המשרד, החתימה, תחומי העיסוק, מערכת ניהול התיקים, הנתיבים, הקונקטורים והסגנון, ואינם ממציאים ערך שלא נמסר.

### מה צריך לפני ההתקנה

- Python 3 עם `python-docx`.
- ל-PDF: LibreOffice. גופני David, Times New Roman ו-Arial אינם כלולים (רישיון Microsoft); ראו `skills/build-appendix-pdf/fonts/README.md`.

### התקנה

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install legal-drafting@marcus-law-public
```

### מדריך מלא: Windows עם אפליקציית Claude Desktop

1. פתחו את אפליקציית Claude, ואז **Settings** (מהתפריט שליד השם, בפינה השמאלית התחתונה) ← **Plugins** ← **Add marketplace**, והזינו `PointStarIL/marcus-law-public-plugins`.
2. התקינו קודם את **law-office-profile**, ואחריו את **legal-drafting**.
3. אם הפלאגאין משתמש בסקריפטים, התקינו את חבילות Python בפקודה אחת ב-PowerShell:

   ```powershell
   py -m pip install python-docx pymupdf pypdf pillow python-bidi lxml
   ```
4. אם אין Python במחשב: ב-PowerShell `winget install Python.Python.3.12`, סגרו ופתחו מחדש את PowerShell, ובדקו `py --version`.
5. פתחו משימה חדשה (Cowork) או סשן מקומי בלשונית **Code**, וחברו את תיקיית העבודה של המשרד.
6. כתבו ל-Claude **"הגדרה ראשונית"**. בסוף הראיון הפרופיל נשמר בשורש התיקייה (`law-office-profile.md`).
7. מכאן עובדים כרגיל.

### שימוש

כתבו למשל: "תבנה לי מסמך וורד בעברית לבקשה להארכת מועד" או "כרוך את הנספחים לכתב התביעה".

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
/plugin uninstall legal-drafting@marcus-law-public
```

</div>

---

## English

### What it does

| Skill | What it does |
|---|---|
| `hebrew-docx-engine` | Shared Hebrew DOCX engine. |
| `edit-legal-docx` | Legal document structure and advanced editing. |
| `word-comments` | Real Word comments and document snapshots. |
| `clone-case-document` | Clones an existing office document, text only. |
| `build-appendix-pdf` | Numbers, binds and cross-checks appendices into a court-ready PDF. |
| `labor-demand-letter` | Labor-law demand letter draft. |
| `pre-send-check` | Final check before sending. |

The skills know nothing about your firm until you build an **office profile** with `cold-start-interview` (plugin `law-office-profile`). They read your firm name, signature, practice areas, case-management system, paths, connectors and style from it, and never invent a missing value. The skills themselves are written in Hebrew.

### Prerequisites

- Python 3 with python-docx.
- For PDF: LibreOffice. Microsoft fonts are not bundled; see `skills/build-appendix-pdf/fonts/README.md`.

### Install

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install legal-drafting@marcus-law-public
```

### Full walkthrough: Windows with the Claude Desktop app

1. In the Claude app open **Settings** → **Plugins** → **Add marketplace** and enter `PointStarIL/marcus-law-public-plugins`.
2. Install **law-office-profile** first, then **legal-drafting**.
3. Install the Python packages: `py -m pip install python-docx pymupdf pypdf pillow python-bidi lxml`.
4. No Python? In PowerShell run `winget install Python.Python.3.12`, reopen PowerShell, check `py --version`.
5. Start a Cowork task or a local **Code** session and connect your office working folder.
6. Tell Claude "initial setup". The profile is saved as `law-office-profile.md` in that folder.

### Usage

Ask, for example: "bind the appendices to this statement of claim".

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
/plugin uninstall legal-drafting@marcus-law-public
```

## License

MIT. See the repository [LICENSE](../../LICENSE).
