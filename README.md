# A_CONSTRUCTION – SVG + Landing Page Pack

Denne pakke indeholder:
1) **SVG-optimering** (uden Node) via `scripts/optimize_svg.py`
2) **Produktionklar forside** `index.html` (struktur: header/nav/sektioner/projekter/kontakt)
3) **Ultra-performance version** `index.perf.html` (preload + inline critical CSS + non-blocking JS)

## 1) Indsæt din SVG (blueprint-baggrund)
Gem din fulde SVG som:
`assets/svg/blueprint.original.svg`

> Tip: Du kan bare kopiere hele din SVG-kode fra dit værktøj og indsætte i filen.

## 2) Kør optimering
Kør (Python 3):
```bash
python3 scripts/optimize_svg.py assets/svg/blueprint.original.svg assets/svg/blueprint.optimized.svg
```

Det laver en *sikker* minify:
- fjerner kommentarer
- fjerner unødvendige mellemrum/linjeskift
- komprimerer gentagne mellemrum
- (valgfrit) kan fjerne `metadata`, `title`, `desc` hvis du ønsker (se flags i scriptet)

## 3) Brug SVG’en i siden
Standard-siden (`index.html`) bruger:
- `assets/svg/blueprint.optimized.svg` som hero-baggrund

Ultra-performance (`index.perf.html`) bruger:
- preload af SVG
- critical CSS inline
- defer på JS

## 4) Tilpas indhold
Redigér:
- `assets/js/site.js`
- tekst/sektioner i `index.html`

God fornøjelse 🚧
