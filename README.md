# LHandwriting

Eine reguläre Webfont aus der handschriftlichen Zeichenvorlage. Die gezeichneten Vektorstriche wurden direkt aus dem PDF ausgewertet; die darin eingebetteten Systemschriften wurden nicht übernommen.

## Vorschau

`preview/index.html` zeigt alle Zeichen und bietet ein Textfeld. Lokal öffnen oder aus diesem Ordner mit `python -m http.server 8000` starten und `http://localhost:8000/preview/` aufrufen.

## Einbinden

Den Ordner `dist/` gemeinsam mit der Website ausliefern und das Stylesheet einbinden:

```html
<link rel="stylesheet" href="/dist/lhandwriting.css">
<style>
  .handschrift { font-family: "LHandwriting", system-ui, sans-serif; }
</style>
```

- **WOFF2**: Hauptformat für Websites.
- **TTF**: Alternative für Programme und lokale Installation.
- **Zeichensatz**: A–Z, a–z, 0–9, Leerzeichen, ä ö ü Ä Ö Ü und 25 Satzzeichen. Das umfasst Punkt, Komma, Doppelpunkt, Semikolon, Frage- und Ausrufezeichen, drei Strichlängen, Auslassungspunkte, Anführungszeichen, Apostroph und Klammern. ß/ẞ, weitere Akzente und Symbole wie € oder % bleiben der Ersatzschrift überlassen.

## Neu bauen

`source/glyphs.json` enthält die editierbaren Konturen und Zeichenbreiten in einem Raster von 1.000 Einheiten pro Em. Die abgeleiteten Umlaute und gezeichneten Satzzeichen stehen separat in `source/german-glyphs.json`. Die Umlautpunkte stammen aus der i-Kontur; das kleine ü übernimmt die Form aus Tafelzauber. Das Original-PDF ist nicht enthalten.

```sh
python -m pip install -r tools/requirements.txt
python tools/build_font.py
```
