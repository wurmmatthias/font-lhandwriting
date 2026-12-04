# Schrift Handschrift

Eine reguläre Webfont aus der handschriftlichen Zeichenvorlage. Die gezeichneten Vektorstriche wurden direkt aus dem PDF ausgewertet; die darin eingebetteten Systemschriften wurden nicht übernommen.

## Vorschau

`preview/index.html` zeigt alle Zeichen und bietet ein Textfeld. Lokal öffnen oder aus diesem Ordner mit `python -m http.server 8000` starten und `http://localhost:8000/preview/` aufrufen.

## Einbinden

Den Ordner `dist/` gemeinsam mit der Website ausliefern und das Stylesheet einbinden:

```html
<link rel="stylesheet" href="/dist/schrift-handschrift.css">
<style>
  .handschrift { font-family: "Schrift Handschrift", system-ui, sans-serif; }
</style>
```

- **WOFF2**: Hauptformat für Websites.
- **TTF**: Alternative für Programme und lokale Installation.
- **Zeichensatz**: A–Z, a–z, 0–9 und Leerzeichen. Umlaute, ß, Akzente und Satzzeichen sind nicht Teil der Vorlage und kommen aus der gewählten Ersatzschrift.

## Neu bauen

`source/glyphs.json` enthält die editierbaren Konturen und Zeichenbreiten in einem Raster von 1.000 Einheiten pro Em. Das Original-PDF ist nicht enthalten.

```sh
python -m pip install -r tools/requirements.txt
python tools/build_font.py
```
