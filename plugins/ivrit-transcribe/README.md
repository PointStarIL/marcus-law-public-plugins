# ivrit-transcribe

תמלול הקלטות בעברית עם ivrit.ai, על שרת בחשבון ה-RunPod שלך | Hebrew transcription with ivrit.ai on your own RunPod account

[עברית](#עברית) | [English](#english) | [חזרה לכל הפלאגאינים / All plugins](../../README.md)

---

<div dir="rtl">

## עברית

### מה הפלאגאין עושה

הפלאגאין מתמלל הקלטות בעברית (שיחות טלפון, דיונים, ישיבות, הודעות קוליות) עם המודל המלא של [ivrit.ai](https://ivrit.ai), `whisper-large-v3`. הוא מפריד בין הדוברים ומוסיף חותמות זמן.

התמלול רץ על שרת GPU ב-[RunPod](https://www.runpod.io), **בחשבון שלך**. מכאן נובעים שלושה דברים:

- ההקלטות עוברות רק בחשבון שלך, ולא דרך אף אחד אחר.
- אתה משלם ל-RunPod ישירות, רק על הזמן שהשרת עובד בפועל.
- כשלא מתמללים, השרת כבוי ואין חיוב.

### מדריך מלא: Windows עם אפליקציית Claude Desktop

המדריך הזה מתחיל ממחשב Windows שאין בו כלום חוץ מאפליקציית Claude, ומסתיים בתמלול הראשון. אם אתם עובדים בטרמינל עם Claude Code, דלגו לפרק "מה צריך לפני ההתקנה" שלמטה.

**חשוב:** מתקינים את הפלאגאין מכל מקום באפליקציה, אבל **מתמללים בלשונית Code**, בסשן מקומי על המחשב שלכם. התמלול מריץ סקריפטים שצריכים לקרוא את ההקלטה מהדיסק ולהתחבר ל-RunPod. בצ'אט הרגיל הסקריפטים רצים בסביבה מבודדת בענן, שבדרך כלל אין לה גישה לא לקבצים שלכם ולא ל-RunPod.

#### א. התקנת הכלים (פעם אחת, כחמש דקות)

1. פתחו את **PowerShell**: לחצו על מקש Windows, הקלידו `PowerShell` ולחצו Enter.
2. הדביקו את שלוש הפקודות האלה, אחת אחרי השנייה, ואשרו כל התקנה שמבקשת אישור:

   ```powershell
   winget install Python.Python.3.12
   winget install Gyan.FFmpeg
   winget install Git.Git
   ```

   Git נדרש ל-Claude Code ב-Windows, וגם להורדת הפלאגאין מ-GitHub.
3. **סגרו את PowerShell ופתחו אותו מחדש.** בלי זה Windows לא ימצא את הכלים החדשים.
4. בדקו שהכול מותקן:

   ```powershell
   py --version
   ffmpeg -version
   ```

   אם מופיעים מספרי גרסה, הכול תקין.

> **אם `python` פותח את Microsoft Store:** זה קיצור דרך של Windows. השתמשו ב-`py` במקום ב-`python`, או כבו אותו ב**הגדרות ← אפליקציות ← הגדרות אפליקציה מתקדמות ← כינויים להפעלת אפליקציות**, בשורות של `python.exe` ו-`python3.exe`.

#### ב. חשבון ומפתח ב-RunPod

1. הירשמו ב-[runpod.io](https://www.runpod.io), ובעמוד **Billing** טענו קרדיט (כמה דולרים מספיקים להתחלה).
2. ב-[console.runpod.io](https://console.runpod.io): **Settings** ← **API Keys** ← **Create API Key**, עם הרשאה **All**.
3. העתיקו את המפתח לפנקס זמני (Notepad). RunPod מציג אותו פעם אחת בלבד. **אל תדביקו אותו בשיחה עם Claude.**

#### ג. התקנת הפלאגאין באפליקציה

1. פתחו את אפליקציית Claude, ואז **Settings** (מהתפריט שליד השם, בפינה השמאלית התחתונה) ← **Plugins**.
2. בחרו **Add marketplace** והזינו `PointStarIL/marcus-law-public-plugins`.
3. מצאו ברשימה את **ivrit-transcribe** ולחצו **Install**.
4. עברו ללשונית **Code**, התחילו סשן מקומי ובחרו תיקייה לעבודה, למשל התיקייה שבה שמורות ההקלטות. מכאן והלאה עובדים בלשונית הזו.

**דרך חלופית, מתוך לשונית Code:** בסשן מקומי שלחו `/plugin marketplace add PointStarIL/marcus-law-public-plugins`, לחצו על **+** שליד תיבת ההודעה ובחרו **Add plugins** (או **Plugins** ואז **Browse plugins**), ובחרו את **ivrit-transcribe** עם התקנה לחשבון שלכם (user).

#### ד. הקמת השרת בחשבון שלכם

1. בלשונית Code כתבו ל-Claude: `/transcribe-setup`.
2. Claude ייתן לכם פקודה שמתחילה ב-`py` או ב-`python3`, עם נתיב בתוך מירכאות. העתיקו אותה כמו שהיא.
3. הדביקו אותה ב-**PowerShell** (לא בשיחה) ולחצו Enter.
4. כשמופיע `RunPod API key (input hidden):` הדביקו את המפתח בלחיצה על **הכפתור הימני של העכבר** ולחצו Enter. המפתח לא יוצג על המסך, וזה מכוון.
5. כשמופיעה השורה `Endpoint ID: ...`, ההקמה הסתיימה. חזרו ל-Claude וכתבו "סיימתי", והוא יבדוק שהכול תקין.
6. מומלץ: בצעו את שלב 4 שלמטה (מפתח מוגבל), ומחקו את המפתח מה-Notepad.

#### ה. תמלול ראשון

בלשונית Code כתבו, למשל:

> תמלל את ההקלטה C:\Users\שם\Documents\שיחה.m4a, שני דוברים

אפשר גם לגרור את קובץ ההקלטה לתיבת ההודעה. בתמלול הראשון השרת עולה מאפס, אז זה לוקח כמה דקות נוספות. התוצאה, שלושה קבצים, נשמרת ליד ההקלטה.

### מה צריך לפני ההתקנה

| מה | איך |
|---|---|
| **Claude Code** או אפליקציית Claude למחשב עם תמיכה בפלאגאינים | [claude.com/download](https://claude.com/download) |
| **Python 3.9 ומעלה** | Windows: `winget install Python.Python.3.12`. macOS ולינוקס: בדרך כלל כבר מותקן |
| **ffmpeg** | Windows: `winget install Gyan.FFmpeg`. macOS: `brew install ffmpeg`. לינוקס: `sudo apt install ffmpeg` |
| **חשבון RunPod עם קרדיט** | נרשמים ב-[runpod.io](https://www.runpod.io) וטוענים קרדיט ב-Billing. כמה דולרים מספיקים להרבה שעות תמלול |

אחרי התקנת Python או ffmpeg ב-Windows צריך לפתוח חלון טרמינל חדש, כדי שהפקודות יזוהו.

### שלב 1: יצירת מפתח API ב-RunPod

1. נכנסים ל-[console.runpod.io](https://console.runpod.io).
2. בתפריט: **Settings** ואז **API Keys**, ולוחצים **Create API Key**.
3. נותנים למפתח שם (למשל `transcribe-setup`) ובוחרים הרשאה **All**. ההרשאה המלאה נחוצה רק להקמה הראשונית; בשלב 4 מחליפים אותה במפתח מוגבל.
4. מעתיקים את המפתח. RunPod מציג אותו פעם אחת בלבד.

**לעולם אל תדביק את המפתח בשיחה עם Claude.** הוא מוזן רק בטרמינל, בהקלדה מוסתרת.

### שלב 2: התקנת הפלאגאין

**ב-Claude Code**, מקלידים בשיחה:

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install ivrit-transcribe@marcus-law-public
```

**באפליקציית Claude למחשב:** בהגדרות הפלאגאינים מוסיפים מרקטפלייס לפי כתובת ה-GitHub `PointStarIL/marcus-law-public-plugins`, ומתקינים ממנו את `ivrit-transcribe`.

### שלב 3: הקמת השרת בחשבון שלך

כותבים ל-Claude:

```
/transcribe-setup
```

Claude יבדוק אם יש כבר הגדרה, ואם אין, ייתן לך פקודה אחת להעתיק לטרמינל. היא נראית בערך כך:

```
python3 "<נתיב הפלאגאין>/scripts/setup.py"
```

ב-Windows אפשר להחליף את `python3` ב-`python` או ב-`py`.

הסקריפט מבקש את המפתח (ההקלדה לא מוצגת על המסך), ואז:

- יוצר בחשבון ה-RunPod שלך נקודת קצה (endpoint) בשם `ivrit-transcribe`;
- מגדיר אותה ל-0 עד 1 שרתים, כך שכשאין עבודה אין חיוב, ולא ירוצו כמה שרתים במקביל בטעות;
- שומר את המפתח ואת מזהה נקודת הקצה בקובץ הגדרות פרטי במחשב שלך.

כשהסקריפט מסיים, אומרים ל-Claude שסיימת, והוא יוודא שהכול תקין.

### שלב 4 (מומלץ): החלפה למפתח מוגבל

המפתח מהשלב הראשון יכול לעשות הכול בחשבון. לשימוש יומיומי עדיף מפתח שמוגבל לנקודת הקצה של התמלול בלבד:

1. ב-RunPod, **Settings** ואז **API Keys**, יוצרים מפתח חדש עם הרשאה **Restricted**, ונותנים לו גישה רק לנקודת הקצה `ivrit-transcribe`.
2. בטרמינל מריצים את אותה פקודה מהשלב הקודם, עם התוספת `--replace-key`. הסקריפט יבקש את המפתח החדש ויבדוק שהוא עובד.
3. חוזרים ל-RunPod ומוחקים את מפתח ה-All.

### שימוש

כותבים ל-Claude בשפה חופשית, למשל:

> תמלל את ההקלטה C:\recordings\call-with-client.m4a, יש בה שני דוברים

או בפקודה:

```
/transcribe C:\recordings\call-with-client.m4a 2
```

המספר בסוף הוא מספר הדוברים. הוא לא חובה, אבל כשהוא ידוע ההפרדה בין הדוברים טובה בהרבה.

**מה מקבלים:** שלושה קבצים בתיקייה של ההקלטה:

| קובץ | תוכן |
|---|---|
| `<שם>.transcript.txt` | התמלול בפסקאות, עם חותמת זמן ותווית דובר לכל פסקה |
| `<שם>.transcript.srt` | כתוביות, לשימוש בנגן וידאו או לעריכה |
| `<שם>.transcript.json` | הנתונים המלאים של המודל |

דוגמה לקובץ הטקסט:

```
[00:00:00] דובר 1: שלום, מדבר חיים.

[00:00:02] דובר 2: כן, אני שומעת אותך.
```

אחרי התמלול אפשר לבקש מ-Claude להחליף את "דובר 1" ו"דובר 2" בשמות, לסכם את השיחה, או להפיק ממנה מסמך Word.

**כדאי לדעת:**

- **תמלול ראשון אחרי הפסקה** לוקח כמה דקות נוספות, כי השרת מופעל מאפס. זה תקין.
- **מודל מהיר:** אם המהירות חשובה יותר מהדיוק, בקשו "תמלול מהיר". הפלאגאין יעבור למודל turbo.
- **הקלטה של דובר אחד:** בקשו תמלול בלי הפרדת דוברים.
- **הקלטות ארוכות משעה** מתחלקות אוטומטית לחלקים. חותמות הזמן נשמרות רציפות, אבל הדוברים מזוהים מחדש בכל חלק, ולכן כדאי לבדוק את התוויות במעבר בין החלקים.
- **סוגי קבצים:** כל פורמט ש-ffmpeg קורא, כולל m4a, mp3, wav, ogg, opus, ואפילו וידאו (mp4).

### עדכון הפלאגאין

ב-Claude Code:

```
/plugin marketplace update marcus-law-public
/plugin update ivrit-transcribe@marcus-law-public
```

אם העדכון כולל גרסה חדשה של השרת, מריצים אחריו שוב `/transcribe-setup`. ההגדרה מעדכנת את נקודת הקצה הקיימת, ולא יוצרת חדשה.

### עלויות

- RunPod מחייב לפי שניות של זמן GPU, כולל זמן העלייה של השרת. המחיר תלוי בכרטיס שהוקצה; את החיוב בפועל רואים ב-RunPod תחת **Billing**.
- כשאין תמלול, אין שרת פעיל ואין חיוב.
- RunPod מכבה אוטומטית נקודת קצה שלא הייתה בשימוש 7 ימים. אם תמלול נתקע בתור, מריצים `/transcribe-setup`, והוא מחזיר את נקודת הקצה לפעולה.

### פרטיות ואבטחה

- ההקלטות נשלחות רק לנקודת הקצה שבחשבון שלך. אף צד אחר, כולל מפתחי הפלאגאין, לא מקבל אותן.
- המפתח נשמר בקובץ הגדרות פרטי:
  - Windows: `%APPDATA%\ivrit-transcribe\config.json`
  - macOS: `~/Library/Application Support/ivrit-transcribe/config.json`
  - לינוקס: `~/.config/ivrit-transcribe/config.json`
- כדי לא לשמור את המפתח בקובץ בכלל, אפשר להגדיר במקום זאת את משתני הסביבה `RUNPOD_API_KEY` ו-`IVRIT_ENDPOINT_ID`.
- Claude לא יבקש ממך את המפתח בשיחה. אם הדבקת אותו בשיחה בטעות, מחק אותו ב-RunPod וצור חדש.

### תקלות נפוצות

| מה רואים | מה עושים |
|---|---|
| `ffmpeg is not installed` | מתקינים ffmpeg (ראו למעלה) ופותחים טרמינל חדש |
| `python3` לא מזוהה ב-Windows | משתמשים ב-`python` או ב-`py` |
| שגיאה 401 או 403 | המפתח שגוי, בוטל, או מוגבל לנקודת קצה אחרת. מריצים את פקודת ההגדרה עם `--new-key` |
| `This key cannot create endpoints` | בהקמה הראשונה צריך מפתח עם הרשאה All |
| התמלול תקוע ב-`IN_QUEUE` יותר מ-15 דקות | מריצים `/transcribe-setup` שוב; אם זה לא עוזר, ייתכן שאין כרגע GPU פנוי, ומנסים שוב מאוחר יותר |
| הפרדת דוברים חלשה | מציינים את מספר הדוברים המדויק |

### הסרה

1. ב-Claude Code: `/plugin uninstall ivrit-transcribe@marcus-law-public`.
2. ב-RunPod: **Serverless**, בוחרים את `ivrit-transcribe` ומוחקים.
3. מוחקים את תיקיית ההגדרות (הנתיבים בפרק "פרטיות ואבטחה") ואת מפתח ה-API ב-RunPod.

</div>

---

## English

### What it does

The plugin transcribes Hebrew recordings (phone calls, hearings, meetings, voice messages) with [ivrit.ai](https://ivrit.ai)'s full `whisper-large-v3` model. It separates speakers and adds timestamps.

Transcription runs on a GPU server on [RunPod](https://www.runpod.io), **in your own account**. That means:

- Your recordings only pass through your own account, never through anyone else.
- You pay RunPod directly, and only for the time the server is actually working.
- When nothing is being transcribed, the server is off and nothing is billed.

### Full walkthrough: Windows with the Claude Desktop app

This guide starts from a Windows PC with nothing but the Claude app and ends with your first transcript. If you use Claude Code in a terminal, skip to "Prerequisites".

**Important:** you can install the plugin from anywhere in the app, but **transcribe in the Code tab**, in a local session on your computer. Transcription runs scripts that need to read the recording from your disk and connect to RunPod. In the regular chat, scripts run in an isolated cloud environment that usually can't reach your files or RunPod.

#### A. Install the tools (once, about five minutes)

1. Open **PowerShell**: press the Windows key, type `PowerShell`, press Enter.
2. Paste these three commands one at a time, approving any install prompts:

   ```powershell
   winget install Python.Python.3.12
   winget install Gyan.FFmpeg
   winget install Git.Git
   ```

   Claude Code on Windows needs Git, and it's also used to download the plugin from GitHub.
3. **Close PowerShell and open it again.** Otherwise Windows won't find the new tools.
4. Check the install:

   ```powershell
   py --version
   ffmpeg -version
   ```

   If both print version numbers, you're set.

> **If `python` opens the Microsoft Store:** that's a Windows shortcut. Use `py` instead of `python`, or turn it off under **Settings → Apps → Advanced app settings → App execution aliases** for `python.exe` and `python3.exe`.

#### B. RunPod account and key

1. Sign up at [runpod.io](https://www.runpod.io) and add credit on the **Billing** page (a few dollars is plenty to start).
2. In [console.runpod.io](https://console.runpod.io): **Settings → API Keys → Create API Key**, with **All** permissions.
3. Copy the key into a temporary Notepad window. RunPod shows it only once. **Don't paste it into a chat with Claude.**

#### C. Install the plugin in the app

1. Open the Claude app, then **Settings** (from the menu next to your name, bottom left) → **Plugins**.
2. Choose **Add marketplace** and enter `PointStarIL/marcus-law-public-plugins`.
3. Find **ivrit-transcribe** in the list and click **Install**.
4. Switch to the **Code** tab, start a local session, and pick a working folder, for example the folder with your recordings. Work in this tab from here on.

**Alternative, from the Code tab:** in a local session, send `/plugin marketplace add PointStarIL/marcus-law-public-plugins`, click **+** next to the prompt box, choose **Add plugins** (or **Plugins**, then **Browse plugins**), and install **ivrit-transcribe** for your user account.

#### D. Set up the server in your account

1. In the Code tab, tell Claude: `/transcribe-setup`.
2. Claude gives you a command that starts with `py` or `python3` and has a quoted path. Copy it exactly.
3. Paste it into **PowerShell** (not into the chat) and press Enter.
4. At `RunPod API key (input hidden):`, paste the key with a **right mouse click** and press Enter. The key isn't shown on screen; that's intended.
5. When you see `Endpoint ID: ...`, setup is done. Go back to Claude, say you're done, and it will check that everything works.
6. Recommended: do step 4 below (restricted key), and clear the key from Notepad.

#### E. First transcription

In the Code tab, write for example:

> Transcribe C:\Users\name\Documents\call.m4a, two speakers

You can also drag the recording into the prompt box. The first run starts the server from scratch, so it takes a few extra minutes. The result, three files, is saved next to the recording.

### Prerequisites

| What | How |
|---|---|
| **Claude Code**, or the Claude desktop app with plugin support | [claude.com/download](https://claude.com/download) |
| **Python 3.9+** | Windows: `winget install Python.Python.3.12`. macOS and Linux: usually preinstalled |
| **ffmpeg** | Windows: `winget install Gyan.FFmpeg`. macOS: `brew install ffmpeg`. Linux: `sudo apt install ffmpeg` |
| **A RunPod account with credit** | Sign up at [runpod.io](https://www.runpod.io) and add credit under Billing. A few dollars covers many hours of transcription |

On Windows, open a new terminal window after installing Python or ffmpeg so the commands are found.

### Step 1: Create a RunPod API key

1. Go to [console.runpod.io](https://console.runpod.io).
2. Open **Settings**, then **API Keys**, and click **Create API Key**.
3. Name it (for example `transcribe-setup`) and choose **All** permissions. Full access is only needed for the one-time setup; step 4 replaces it with a restricted key.
4. Copy the key. RunPod shows it only once.

**Never paste the key into a chat with Claude.** It is entered only in a terminal, with hidden input.

### Step 2: Install the plugin

**In Claude Code**, type in a chat:

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install ivrit-transcribe@marcus-law-public
```

**In the Claude desktop app:** in the plugin settings, add a marketplace by its GitHub address `PointStarIL/marcus-law-public-plugins` and install `ivrit-transcribe` from it.

### Step 3: Set up the server in your account

Tell Claude:

```
/transcribe-setup
```

Claude checks whether you are already set up. If not, it gives you a single command to paste into your terminal, roughly:

```
python3 "<plugin path>/scripts/setup.py"
```

On Windows you can use `python` or `py` instead of `python3`.

The script asks for the key (typing is hidden), then:

- creates a serverless endpoint named `ivrit-transcribe` in your RunPod account;
- limits it to 0 to 1 workers, so idle time costs nothing and several servers never run at once by accident;
- saves the key and endpoint ID in a private config file on your computer.

When it finishes, tell Claude you're done and it will verify everything works.

### Step 4 (recommended): Switch to a restricted key

The key from step 1 can do anything in your account. For daily use, a key limited to the transcription endpoint is safer:

1. In RunPod, **Settings**, then **API Keys**, create a new key with **Restricted** permissions and give it access to the `ivrit-transcribe` endpoint only.
2. In your terminal, run the same command as in step 3 with `--replace-key` added. The script asks for the new key and checks that it works.
3. Back in RunPod, delete the All key.

### Usage

Ask Claude in plain language, for example:

> Transcribe C:\recordings\client-call.m4a, there are two speakers

or use the command:

```
/transcribe C:\recordings\client-call.m4a 2
```

The trailing number is the number of speakers. It's optional, but when you know it, speaker separation is much better.

**Output:** three files next to the recording:

| File | Contents |
|---|---|
| `<name>.transcript.txt` | The transcript in paragraphs, each with a timestamp and speaker label |
| `<name>.transcript.srt` | Subtitles, for a video player or editing |
| `<name>.transcript.json` | The model's full output |

Example of the text file:

```
[00:00:00] דובר 1: שלום, מדבר חיים.

[00:00:02] דובר 2: כן, אני שומעת אותך.
```

Afterwards you can ask Claude to replace "דובר 1" and "דובר 2" (Speaker 1, Speaker 2) with names, summarize the call, or turn it into a Word document.

**Good to know:**

- **The first transcription after a break** takes a few extra minutes while the server starts. That's normal.
- **Fast mode:** if speed matters more than accuracy, ask for a "fast transcription" and the plugin switches to the turbo model.
- **Single speaker:** ask for a transcription without speaker separation.
- **Recordings over an hour** are split into parts automatically. Timestamps stay continuous, but speakers are identified separately in each part, so check the labels where the parts meet.
- **File types:** anything ffmpeg can read, including m4a, mp3, wav, ogg, opus, and even video (mp4).

### Updating

In Claude Code:

```
/plugin marketplace update marcus-law-public
/plugin update ivrit-transcribe@marcus-law-public
```

If an update ships a new server version, run `/transcribe-setup` again afterwards. It updates your existing endpoint rather than creating a new one.

### Costs

- RunPod bills per second of GPU time, including server start-up. The rate depends on the card assigned; you can see actual charges in RunPod under **Billing**.
- No transcription means no running server and no charge.
- RunPod automatically disables endpoints unused for 7 days. If a job sits in the queue, run `/transcribe-setup` to bring the endpoint back.

### Privacy and security

- Recordings are sent only to the endpoint in your own account. Nobody else, including the plugin's authors, receives them.
- The key is stored in a private config file:
  - Windows: `%APPDATA%\ivrit-transcribe\config.json`
  - macOS: `~/Library/Application Support/ivrit-transcribe/config.json`
  - Linux: `~/.config/ivrit-transcribe/config.json`
- To avoid storing the key in a file at all, set the `RUNPOD_API_KEY` and `IVRIT_ENDPOINT_ID` environment variables instead.
- Claude will never ask for your key in the chat. If you pasted it by mistake, delete it in RunPod and create a new one.

### Troubleshooting

| What you see | What to do |
|---|---|
| `ffmpeg is not installed` | Install ffmpeg (see above) and open a new terminal |
| `python3` not found on Windows | Use `python` or `py` |
| Error 401 or 403 | The key is wrong, revoked, or restricted to a different endpoint. Run the setup command with `--new-key` |
| `This key cannot create endpoints` | The first setup needs a key with All permissions |
| Job stuck in `IN_QUEUE` for over 15 minutes | Run `/transcribe-setup` again; if that doesn't help, no GPU may be free right now, so try again later |
| Poor speaker separation | Give the exact number of speakers |

### Uninstalling

1. In Claude Code: `/plugin uninstall ivrit-transcribe@marcus-law-public`.
2. In RunPod: **Serverless**, select `ivrit-transcribe` and delete it.
3. Delete the config folder (paths under "Privacy and security") and the API key in RunPod.
