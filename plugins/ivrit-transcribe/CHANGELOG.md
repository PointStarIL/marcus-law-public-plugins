# CHANGELOG: ivrit-transcribe

---

## [1.0.1] - 2026-12-06

### שונה
- `plugin.json`: שדה author כולל את כתובת הריפו במקום כתובת מייל.

## [1.0.0] - 2026-12-02

### נוסף
- `hebrew-transcribe`: סקיל תמלול עם המודל המלא `ivrit-ai/whisper-large-v3-ct2`, הפרדת דוברים, ופיצול אוטומטי של הקלטות ארוכות משעה.
- `scripts/setup.py`: יצירה אוטומטית של נקודת קצה בחשבון ה-RunPod של המשתמש ממפתח API, החלפה למפתח Restricted, ובדיקת תקינות.
- `scripts/transcribe.py`: דחיסה ל-Opus, שליחה, המתנה, והפקת TXT, SRT ו-JSON.
- פקודות `/transcribe` ו-`/transcribe-setup`.
- אימג' worker: `ghcr.io/pointstaril/ivrit-transcribe-worker:1.0.0`.
