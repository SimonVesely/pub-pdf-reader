# pub-pdf-reader

Public PDF reader for presentations – static site on GitHub Pages.

**URL:** https://simonvesely.github.io/pub-pdf-reader/

## Přidání / odebrání PDF

```sh
cp ~/Downloads/prezentace.pdf pdf/          # nebo pdf/<předmět>/prezentace.pdf
git add -A && git commit -m "add prezentace" && git push
```

Odebrání: `git rm pdf/soubor.pdf && git commit -m "remove" && git push`.
Po pushi GitHub Action vygeneruje `files.json` a nasadí web (cca 1 min).
Podsložky v `pdf/` se na webu zobrazí jako štítek a dá se podle nich hledat.

## Jednorázové nastavení

GitHub → repo → **Settings → Pages → Source: GitHub Actions**.

## Lokální náhled

```sh
python3 scripts/gen_index.py && python3 -m http.server
# http://localhost:8000
```
