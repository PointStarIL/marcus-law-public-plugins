# Fonts for build-appendix-pdf

This folder is **empty on purpose**. The Microsoft fonts that Word uses for Hebrew legal
documents (David, Times New Roman, Arial, Arial Narrow) are licensed by Microsoft and may not be
redistributed in a public repository.

`install_fonts.ensure_fonts_installed()` runs before every binding. If David, Times New Roman and
Arial are already known to fontconfig, it does nothing. Otherwise it copies any `.ttf` / `.otf`
it finds in this folder into `~/.fonts` and refreshes `fc-cache`.

## How to get matching output

Choose one:

1. **Your own licensed copies (closest to Word).** On a Windows machine with Office, copy
   `david.ttf`, `davidbd.ttf`, `times*.ttf`, `arial*.ttf` from `C:\Windows\Fonts` into this
   folder on the machine where the skill runs. Use them only where your Microsoft license allows.
2. **Open-source substitutes.** On Debian/Ubuntu: `sudo apt-get install culmus fonts-liberation`
   (David CLM for David; Liberation Serif/Sans are metric-compatible with Times New Roman/Arial).
   Page breaks may differ slightly from Word.

Never commit font files to this repository.
