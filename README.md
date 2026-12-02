# marcus-law-public-plugins

פלאגאינים ציבוריים ל-Claude ממשרד עורכי דין חיים מרכוס.

## ivrit-transcribe: תמלול עברית עם ivrit.ai

תמלול הקלטות בעברית עם המודל המלא של [ivrit.ai](https://ivrit.ai) (`whisper-large-v3`), כולל הפרדת דוברים וחותמות זמן. התמלול רץ על נקודת קצה ב-RunPod **בחשבון שלך**: ההקלטות לא עוברות דרך אף אחד אחר, ואתה משלם רק על זמן התמלול בפועל.

### מה צריך

1. חשבון ב-[RunPod](https://www.runpod.io) עם קרדיט.
2. מפתח API: ב-RunPod, **Settings → API Keys → Create API Key**, הרשאה **All**.
3. Python 3.9 ומעלה, ו-ffmpeg:
   - Windows: `winget install Gyan.FFmpeg`
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`
4. Claude Code, או אפליקציית Claude עם תמיכה בפלאגאינים.

### התקנה

ב-Claude Code:

```
/plugin marketplace add PointStarIL/marcus-law-public-plugins
/plugin install ivrit-transcribe@marcus-law-public
```

אחר כך כתוב לקלוד `/transcribe-setup`. הוא ייתן לך פקודה אחת להריץ בטרמינל, שתבקש את המפתח (בהקלדה מוסתרת) ותקים לבד את נקודת הקצה בחשבון שלך.

### שימוש

```
/transcribe C:\recordings\call.m4a 2
```

או פשוט: "תמלל את ההקלטה הזאת". מתקבלים שלושה קבצים ליד ההקלטה: טקסט עם דוברים וחותמות זמן, כתוביות SRT, ו-JSON.

### עדכונים

```
/plugin marketplace update marcus-law-public
/plugin update ivrit-transcribe@marcus-law-public
```

אם עדכון מחליף את האימג' של השרת, הרץ שוב `/transcribe-setup` והוא יעדכן את נקודת הקצה שלך.

### עלויות ואבטחה

- נקודת הקצה מוגדרת ל-0 עד 1 שרתים. כשאין תמלול, אין חיוב. הרצה ראשונה אחרי הפסקה לוקחת כמה דקות נוספות.
- המפתח נשמר בקובץ הגדרות פרטי במחשב שלך (`%APPDATA%\ivrit-transcribe\config.json` ב-Windows, `~/.config/ivrit-transcribe/config.json` בלינוקס, `~/Library/Application Support/ivrit-transcribe/` ב-macOS). אפשר במקום זאת להגדיר את משתני הסביבה `RUNPOD_API_KEY` ו-`IVRIT_ENDPOINT_ID`.
- מומלץ אחרי ההגדרה ליצור מפתח **Restricted** שמוגבל לנקודת הקצה `ivrit-transcribe` בלבד, ולהחליף אליו עם `/transcribe-setup`.
- לעולם אל תדביק את המפתח בשיחה עם קלוד.

## מבנה הריפו

| נתיב | מה יש בו |
|---|---|
| `.claude-plugin/marketplace.json` | המרקטפלייס `marcus-law-public` |
| `plugins/ivrit-transcribe/` | הפלאגאין: סקיל, פקודות וסקריפטים |
| `workers/ivrit-transcribe/` | קוד השרת ב-RunPod (Dockerfile ו-handler) |
| `.github/workflows/build-worker.yml` | בונה ומפרסם את האימג' ל-`ghcr.io` בתגית `worker-v*` |

## למתחזק: שחרור גרסה

- **שינוי בפלאגאין בלבד:** מעלים `version` ב-`plugins/ivrit-transcribe/.claude-plugin/plugin.json`, מוסיפים רשומה ב-`CHANGELOG.md`, וממזגים ל-`main`.
- **שינוי בשרת:** מעדכנים את `workers/ivrit-transcribe/`, מתייגים `worker-vX.Y.Z` ודוחפים את התגית. אחרי שהבנייה ב-Actions הצליחה, מעדכנים את `WORKER_IMAGE` ב-`scripts/_common.py` ומשחררים גרסת פלאגאין.

## רישיונות

קוד הריפו ברישיון MIT. קוד השרת מבוסס על [ivrit-ai/runpod-serverless](https://github.com/ivrit-ai/runpod-serverless) (MIT). המודלים: `ivrit-ai/whisper-large-v3-ct2` (Apache-2.0), `ivrit-ai/pyannote-speaker-diarization-3.1` (MIT).

---

**English:** Claude plugin for Hebrew speech-to-text with ivrit.ai's full Whisper model, running on a serverless endpoint in *your own* RunPod account. Install with `/plugin marketplace add PointStarIL/marcus-law-public-plugins`, then `/plugin install ivrit-transcribe@marcus-law-public`, then run `/transcribe-setup`.
