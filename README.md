# marcus-law-public-plugins

[עברית](#עברית) | [English](#english)

---

<div dir="rtl">

## עברית

פלאגאינים ציבוריים ל-Claude ממשרד עורכי דין חיים מרכוס. כרגע יש כאן פלאגאין אחד: **ivrit-transcribe**.

### מה הפלאגאין עושה

הפלאגאין מתמלל הקלטות בעברית (שיחות טלפון, דיונים, ישיבות, הודעות קוליות) עם המודל המלא של [ivrit.ai](https://ivrit.ai), `whisper-large-v3`. הוא מפריד בין הדוברים ומוסיף חותמות זמן.

התמלול רץ על שרת GPU ב-[RunPod](https://www.runpod.io), **בחשבון שלך**. מכאן נובעים שלושה דברים:

- ההקלטות עוברות רק בחשבון שלך, ולא דרך אף אחד אחר.
- אתה משלם ל-RunPod ישירות, רק על הזמן שהשרת עובד בפועל.
- כשלא מתמללים, השרת כבוי ואין חיוב.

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

Public Claude plugins from the Chaim Marcus Law Office. There is currently one plugin here: **ivrit-transcribe**.

### What it does

The plugin transcribes Hebrew recordings (phone calls, hearings, meetings, voice messages) with [ivrit.ai](https://ivrit.ai)'s full `whisper-large-v3` model. It separates speakers and adds timestamps.

Transcription runs on a GPU server on [RunPod](https://www.runpod.io), **in your own account**. That means:

- Your recordings only pass through your own account, never through anyone else.
- You pay RunPod directly, and only for the time the server is actually working.
- When nothing is being transcribed, the server is off and nothing is billed.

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

---

## For maintainers

| Path | Contents |
|---|---|
| `.claude-plugin/marketplace.json` | The `marcus-law-public` marketplace |
| `plugins/ivrit-transcribe/` | The plugin: skill, commands, scripts, `CHANGELOG.md` |
| `workers/ivrit-transcribe/` | The RunPod worker (Dockerfile and handler) |
| `.github/workflows/build-worker.yml` | Builds and publishes the image to `ghcr.io` (tag `worker-v*` or manual run) |
| `.github/workflows/validate.yml` | Validates skills and manifests and runs `tests/` on every PR |

- **Plugin-only change:** bump `version` in `plugins/ivrit-transcribe/.claude-plugin/plugin.json`, add a `CHANGELOG.md` entry, merge to `main`.
- **Worker change:** edit `workers/ivrit-transcribe/`, run the build workflow with a new version, then update `WORKER_IMAGE` in `plugins/ivrit-transcribe/scripts/_common.py` and release a plugin version.
- Run tests locally: `python3 -m unittest discover -s tests`.

## Licenses

Repository code is MIT. The worker is based on [ivrit-ai/runpod-serverless](https://github.com/ivrit-ai/runpod-serverless) (MIT). Models: `ivrit-ai/whisper-large-v3-ct2` (Apache-2.0), `ivrit-ai/pyannote-speaker-diarization-3.1` (MIT).
