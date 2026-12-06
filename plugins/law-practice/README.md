# law-practice

ניהול תיקים ולקוחות במשרד שמייצג בביטוח לאומי ובדיני עבודה. | Case and client management for firms practicing national insurance and labor law.

[עברית](#עברית) | [English](#english) | [חזרה לכל הפלאגאינים / All plugins](../../README.md)

---

<div dir="rtl">

## עברית

### מה הפלאגאין עושה

| סקיל | מה הוא עושה |
|---|---|
| `intake-quick-screen` | מיון של דקה לפנייה ראשונה. |
| `triage-nii-decision` | מיון החלטה מהמוסד לביטוח לאומי. |
| `organize-client-folder` | ארגון תיקיית לקוח ומסמך סיכום. |
| `screen-employment-claims` | סינון עילות בדיני עבודה מצד העובד. |
| `analyze-adhd-diagnosis` | ניתוח אבחון ADHD מול חוזר הביטוח הלאומי בתביעת ילד נכה. |
| `prepare-hearing` | הכנה לדיון. |
| `summarize-client-meeting` | סיכום פגישה או שיחה עם לקוח. |
| `client-letter` | מכתב או עדכון ללקוח בקול של המשרד. |
| `client-contact` | רישום קשר עם לקוח ומה הובטח. |
| `klear-case-status` | תמונת מצב של התיקים מתוך Klear. |
| `klear-document-drafting` | טיוטות מסמכים בתוך Klear. |
| `close-client-case` | סגירת תיק מסודרת. |
| `btl-fee-quote` | הצעת שכר טרחה והסכם בתיקי ביטוח לאומי, לפי התקרה. |
| `direct-access-report` | דוח "גישה ישירה" ללשכה לסיוע משפטי. |
| `review-grid` | טבלת סקירה מובנית על ערימת מסמכים (תלושים, פרוטוקולים). |
| `triage-office-inbox` | מיון תיבת הדואר של המשרד. |
| `office-check` | בדיקת חיבורים: מה באמת עובד עכשיו. |

הסקיילים לא יודעים דבר על המשרד שלכם עד שבונים **פרופיל משרד**. את הפרופיל בונה הסקיל `cold-start-interview` שבפלאגאין `law-office-profile`, בראיון של כעשר דקות. הסקיילים קוראים ממנו את שם המשרד, החתימה, תחומי העיסוק, מערכת ניהול התיקים, הנתיבים, הקונקטורים והסגנון, ואינם ממציאים ערך שלא נמסר.

### מה צריך לפני ההתקנה

- מומלץ: קונקטור **Klear** (מערכת ניהול תיקים). בלי מערכת, הסקיילים עובדים מול תיקיית התיק ומפרטים מה לא נבדק.
- לא חובה: Gmail, נבו, LawMate.
- Python 3 עם `python-docx` לחלק מהסקיילים, והפלאגאין `legal-drafting` למסמכי Word.

### התקנה

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install law-practice@marcus-law-public
```

### מדריך מלא: Windows עם אפליקציית Claude Desktop

1. פתחו את אפליקציית Claude, ואז **Settings** (מהתפריט שליד השם, בפינה השמאלית התחתונה) ← **Plugins** ← **Add marketplace**, והזינו `PointStarIL/marcus-law-public-plugins`.
2. התקינו קודם את **law-office-profile**, ואחריו את **law-practice**.
3. אם הפלאגאין משתמש בסקריפטים, התקינו את חבילות Python בפקודה אחת ב-PowerShell:

   ```powershell
   py -m pip install python-docx
   ```
4. אם אין Python במחשב: ב-PowerShell `winget install Python.Python.3.12`, סגרו ופתחו מחדש את PowerShell, ובדקו `py --version`.
5. פתחו משימה חדשה (Cowork) או סשן מקומי בלשונית **Code**, וחברו את תיקיית העבודה של המשרד.
6. כתבו ל-Claude **"הגדרה ראשונית"**. בסוף הראיון הפרופיל נשמר בשורש התיקייה (`law-office-profile.md`).
7. מכאן עובדים כרגיל.

### שימוש

כתבו למשל: "מה מצב התיקים?", "הגיעה החלטה מביטוח לאומי" או "תכין הצעת שכר טרחה".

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
/plugin uninstall law-practice@marcus-law-public
```

</div>

---

## English

### What it does

| Skill | What it does |
|---|---|
| `intake-quick-screen` | One-minute intake screen. |
| `triage-nii-decision` | Triage of a National Insurance decision. |
| `organize-client-folder` | Organizes a client folder. |
| `screen-employment-claims` | Screens employment claims. |
| `analyze-adhd-diagnosis` | ADHD diagnosis vs. the NII circular. |
| `prepare-hearing` | Hearing preparation. |
| `summarize-client-meeting` | Client meeting summary. |
| `client-letter` | Client letter. |
| `client-contact` | Client contact log. |
| `klear-case-status` | Case status from Klear. |
| `klear-document-drafting` | Drafting inside Klear. |
| `close-client-case` | Orderly case closing. |
| `btl-fee-quote` | NII fee quote within the legal cap. |
| `direct-access-report` | Legal-aid direct-access report. |
| `review-grid` | Structured review grid. |
| `triage-office-inbox` | Office inbox triage. |
| `office-check` | Integration check. |

The skills know nothing about your firm until you build an **office profile** with `cold-start-interview` (plugin `law-office-profile`). They read your firm name, signature, practice areas, case-management system, paths, connectors and style from it, and never invent a missing value. The skills themselves are written in Hebrew.

### Prerequisites

- Recommended: the Klear connector. Without it, skills work from the case folder.
- Optional: Gmail, Nevo, LawMate.
- Python 3 with python-docx; legal-drafting for Word output.

### Install

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install law-office-profile@marcus-law-public
/plugin install law-practice@marcus-law-public
```

### Full walkthrough: Windows with the Claude Desktop app

1. In the Claude app open **Settings** → **Plugins** → **Add marketplace** and enter `PointStarIL/marcus-law-public-plugins`.
2. Install **law-office-profile** first, then **law-practice**.
3. Install the Python packages: `py -m pip install python-docx`.
4. No Python? In PowerShell run `winget install Python.Python.3.12`, reopen PowerShell, check `py --version`.
5. Start a Cowork task or a local **Code** session and connect your office working folder.
6. Tell Claude "initial setup". The profile is saved as `law-office-profile.md` in that folder.

### Usage

Ask, for example: "what is the status of my cases?".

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
/plugin uninstall law-practice@marcus-law-public
```

## License

MIT. See the repository [LICENSE](../../LICENSE).
