import os
import sys


HTML = """<!doctype html>
<html class="no-js" lang="pl">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Ponad Murami – Konspekty</title>
    <meta name="description" content="Gotowe spotkania formacyjne dla małych grup: cel, pytania, teksty i metody pracy dla animatora. Za darmo, w pięciu językach.">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Ponad Murami">
    <meta property="og:title" content="Konspekty spotkań w małych grupach">
    <meta property="og:description" content="Gotowe spotkania formacyjne: cel, pytania, teksty i metody pracy dla animatora. Za darmo, w pięciu językach.">
    <meta property="og:url" content="https://konspekty.ponadmurami.pl/">
    <meta property="og:image" content="https://konspekty.ponadmurami.pl/pl/_static/pm/og.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta name="twitter:card" content="summary_large_image">
    <meta name="robots" content="index,follow" />

    <link rel="canonical" href="https://konspekty.ponadmurami.pl/" />
    <link rel="alternate" hreflang="pl" href="https://konspekty.ponadmurami.pl/pl/" />
    <link rel="alternate" hreflang="en" href="https://konspekty.ponadmurami.pl/en/" />
    <link rel="alternate" hreflang="es" href="https://konspekty.ponadmurami.pl/es/" />
    <link rel="alternate" hreflang="pt" href="https://konspekty.ponadmurami.pl/pt/" />
    <link rel="alternate" hreflang="fr" href="https://konspekty.ponadmurami.pl/fr/" />
    <link rel="alternate" hreflang="x-default" href="https://konspekty.ponadmurami.pl/" />
    <link rel="shortcut icon" href="./pl/_static/favicon.ico" />

    <!-- System wizualny Ponad Murami (Diakonia → Baza wiedzy → Identyfikacja) -->
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bona+Nova:wght@400&family=Noto+Sans:wght@400;600&display=swap&subset=latin-ext" />
    <style>
      :root {
        --paper: #F5F3EF; --white: #FFFFFF; --ink: #111111; --grey: #555555; --accent: #D9531E;
        --line: 2px solid var(--ink);
        --serif: 'Bona Nova', Georgia, serif; --sans: 'Noto Sans', system-ui, sans-serif;
      }
      * { box-sizing: border-box; }
      html, body { margin: 0; }
      body { background: var(--paper); color: var(--ink); font: 400 16px/24px var(--sans); }
      a { color: var(--ink); }
      .wrap { max-width: 1280px; margin: 0 auto; padding: 0 64px; }
      .label { font: 400 13px/16px var(--sans); text-transform: uppercase; letter-spacing: .14em; color: var(--grey); margin: 0 0 16px; }
      .grid { display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 24px; }

      header { border-bottom: var(--line); }
      header .wrap { display: flex; align-items: center; justify-content: space-between; padding-top: 24px; padding-bottom: 24px; }
      header img { display: block; width: 136px; height: auto; }
      header a.site { text-decoration: none; }
      header a.site:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }

      .hero { padding: 96px 0; }
      .hero .text { grid-column: 1 / span 6; align-self: center; }
      .hero figure { grid-column: 8 / span 5; margin: 0; }
      .hero img { display: block; width: 100%; height: auto; aspect-ratio: 3 / 2; object-fit: cover; }
      h1 { font: 400 64px/72px var(--serif); margin: 0 0 24px; text-wrap: balance; }
      h1 .hl { color: var(--accent); }
      .lead { margin: 0 0 8px; max-width: 34em; }
      .lead + .lead { color: var(--grey); margin-bottom: 48px; }

      /* wejście do konspektów: przycisk z czasownikiem, a nie pasek języków (wyglądał jak przełącznik ustawiony na polski) */
      .read, .langs a { display: inline-flex; align-items: center; justify-content: space-between; gap: 16px; border: var(--line); text-decoration: none; }
      .read { height: 64px; padding: 0 32px; background: var(--ink); color: var(--white); font-size: 20px; margin: 0 0 32px; }
      .langs { display: flex; flex-wrap: wrap; gap: 8px; }
      .langs a { height: 48px; padding: 0 16px; background: var(--white); color: var(--ink); }
      .read:hover, .langs a:hover { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }
      a:focus-visible { outline: 2px solid var(--ink); outline-offset: 4px; }

      .numbers { border-top: var(--line); padding: 64px 0; }
      .numbers .wrap { display: flex; flex-wrap: wrap; gap: 32px 24px; }
      .numbers .item { flex: 1 1 0; min-width: 160px; margin: 0; }
      .num { display: block; font: 400 64px/72px var(--serif); color: var(--accent); }

      .tool { border-top: var(--line); padding: 64px 0; }
      .tool h2 { grid-column: 1 / span 4; font: 400 28px/32px var(--serif); margin: 0; }
      .tool p { grid-column: 6 / span 7; margin: 0; max-width: 42em; font-size: 18px; line-height: 28px; }
      .tool a { text-decoration-thickness: 2px; text-underline-offset: 4px; }

      .get { border-top: var(--line); padding: 64px 0 96px; }
      .get h2 { grid-column: 1 / span 4; font: 400 28px/32px var(--serif); margin: 0; }
      .get p { grid-column: 1 / span 4; margin: 16px 0 0; color: var(--grey); }
      .tiles { grid-column: 6 / span 7; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px; align-self: start; }
      .tile { display: block; background: var(--white); padding: 24px; text-decoration: none; color: var(--ink); }
      .tile:hover, .tile:focus-visible { outline: var(--line); outline-offset: -2px; }
      .tile b { display: block; font: 400 28px/32px var(--serif); margin-top: 8px; }

      footer { border-top: var(--line); }
      footer .wrap { padding-top: 24px; padding-bottom: 32px; color: var(--grey); }
      footer a { text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }

      @media (max-width: 1023px) {
        .wrap { padding: 0 40px; }
        .grid { grid-template-columns: repeat(8, minmax(0, 1fr)); }
        .hero .text, .hero figure { grid-column: 1 / -1; }
        .hero figure { margin-top: 64px; }
        .get h2, .get p, .tiles { grid-column: 1 / -1; }
        .tiles { margin-top: 32px; }
        .tool h2, .tool p { grid-column: 1 / -1; }
        .tool p { margin-top: 16px; }
      }
      @media (max-width: 767px) {
        .wrap { padding: 0 24px; }
        .grid { grid-template-columns: repeat(4, minmax(0, 1fr)); column-gap: 16px; }
        .hero { padding: 64px 0; }
        .hero figure { margin-top: 48px; }
        h1 { font-size: 40px; line-height: 48px; }
        .read { display: flex; padding: 0 24px; }
        .langs { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .numbers { padding: 48px 0; }
        .numbers .item { flex-basis: 40%; min-width: 120px; }
        .num { font-size: 40px; line-height: 48px; }
        .tool { padding: 48px 0; }
        .get { padding: 48px 0 64px; }
        .tiles { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      }
    </style>
  </head>
  <body>
    <header>
      <div class="wrap">
        <a href="https://ponadmurami.pl/"><img src="./pl/_static/pm/logo.svg" alt="Ponad Murami" /></a>
        <a class="site" href="https://ponadmurami.pl/">ponadmurami.pl</a>
      </div>
    </header>
    <main role="main">
      <section class="hero">
        <div class="wrap grid">
          <div class="text">
            <h1>Konspekty <span class="hl">spotkań</span> w&nbsp;małych grupach</h1>
            <p class="lead">Gotowe spotkania formacyjne: cel, pytania, teksty i&nbsp;metody pracy dla animatora. Za darmo, w&nbsp;pięciu językach.</p>
            <p class="lead" lang="en">Ready-to-use outlines for small group meetings, free, in five languages.</p>
            <a class="read" href="./pl/">Czytaj po polsku <span aria-hidden="true">→</span></a>
            <p class="label" id="other">Read online in</p>
            <nav class="langs" aria-labelledby="other">
              <a href="./en/" lang="en">English <span aria-hidden="true">→</span></a>
              <a href="./es/" lang="es">Español <span aria-hidden="true">→</span></a>
              <a href="./pt/" lang="pt">Português <span aria-hidden="true">→</span></a>
              <a href="./fr/" lang="fr">Français <span aria-hidden="true">→</span></a>
            </nav>
          </div>
          <figure>
            __PHOTO__
          </figure>
        </div>
      </section>
      <section class="numbers" aria-label="Liczby">
        <div class="wrap">
          <p class="item"><span class="num">20+</span><span class="label">lat wspólnej drogi</span></p>
          <p class="item"><span class="num">__CYCLES__</span><span class="label">cykli spotkań</span></p>
          <p class="item"><span class="num">__MEETINGS__</span><span class="label">konspektów</span></p>
          __PAGES__
          <p class="item"><span class="num">5</span><span class="label">języków</span></p>
        </div>
      </section>
      <section class="tool">
        <div class="wrap grid">
          <h2>Jak powstają konspekty</h2>
          <p>W&nbsp;tworzeniu konspektów pomaga nam nasze autorskie narzędzie: <a href="https://scriptorium.ponadmurami.pl/pl">Scriptorium – wyszukiwarka cytatów z&nbsp;Biblii, Ojców i&nbsp;dokumentów Kościoła</a>. Pytasz własnymi słowami, a&nbsp;ono znajduje pasujące fragmenty i&nbsp;otwiera je w&nbsp;całym tekście. Za darmo i&nbsp;bez konta.</p>
        </div>
      </section>
      <section class="get">
        <div class="wrap grid">
          <h2>Całość do pobrania</h2>
          <p>Wszystkie konspekty po polsku w&nbsp;jednym pliku: do druku i&nbsp;na czytnik.</p>
          <div class="tiles">
            <a class="tile" href="./pl/konspekty.pdf"><span class="label">Druk</span><b>PDF</b></a>
            <a class="tile" href="./pl/konspekty.epub"><span class="label">Czytnik</span><b>EPUB</b></a>
            <a class="tile" href="./pl/konspekty.mobi"><span class="label">Kindle</span><b>MOBI</b></a>
            <a class="tile" href="./pl/konspekty.docx"><span class="label">Edycja</span><b>DOCX</b></a>
          </div>
        </div>
      </section>
    </main>
    <footer>
      <div class="wrap">Diakonia <a href="https://ponadmurami.pl/">Ponad Murami</a></div>
    </footer>
  </body>
</html>
"""


# Zdjęcia na stronie powitalnej (shared/szablon/sphinx_rtd_theme/static/pm): przy każdym odświeżeniu następne.
PHOTOS = [
    ("foto-pisanie.jpg", "Uczestnik pisze hebrajskie litery na kartce z&nbsp;ćwiczeniem"),
    ("foto-litery.jpg", "Dłoń z&nbsp;pisakiem nad kartką z&nbsp;hebrajskimi literami"),
    ("foto-notatnik.jpg", "Notatnik uczestnika z&nbsp;ogniskiem na okładce, położony na rozłożonych planach"),
    ("foto-otwarty.jpg", "Otwarty notatnik z&nbsp;tekstem spotkania"),
    ("foto-stos.jpg", "Stos notatników uczestnika z&nbsp;ogniskiem na okładce"),
    ("foto-schematy.jpg", "Schematy i&nbsp;odręczne notatki z&nbsp;układania spotkań"),
    ("foto-karteczki.jpg", "Kolorowe karteczki z&nbsp;odpowiedziami rozłożone na stole"),
    ("foto-wydruki.jpg", "Wydrukowane konspekty spotkań rozłożone na stole"),
]


def photo_html() -> str:
    """Skrypt zaraz za obrazkiem wybiera zdjęcie, zanim przeglądarka coś pobierze; bez JS zostaje pierwsze."""
    import html
    import json
    base = "./pl/_static/pm/"
    photos = json.dumps([[base + name, html.unescape(alt)] for name, alt in PHOTOS], ensure_ascii=False)
    return f"""<img id="foto" width="1200" height="800" alt="" />
            <script>
              (function () {{
                var photos = {photos}, i = Math.floor(Math.random() * photos.length);
                try {{
                  var last = parseInt(localStorage.getItem('konspekty-foto'), 10);
                  if (last >= 0) i = (last + 1) % photos.length;
                  localStorage.setItem('konspekty-foto', i);
                }} catch (e) {{}}
                var img = document.getElementById('foto');
                img.alt = photos[i][1];
                img.src = photos[i][0];
              }})();
            </script>
            <noscript><style>#foto {{ display: none; }}</style><img src="{base}{PHOTOS[0][0]}" width="1200" height="800" alt="{PHOTOS[0][1]}" /></noscript>"""


def count_outlines(src: str) -> tuple[int, int]:
    """Cykle = katalogi z index.rst (bez tagów i static), konspekty = pozostałe pliki .rst w nich."""
    cycles = meetings = 0
    for name in sorted(os.listdir(src)):
        path = os.path.join(src, name)
        if name in ("static", "tag") or name.startswith(("_", ".")) or not os.path.isfile(os.path.join(path, "index.rst")):
            continue
        cycles += 1
        meetings += sum(1 for f in os.listdir(path) if f.endswith(".rst") and f != "index.rst")
    return cycles, meetings


def pdf_pages(out_dir: str) -> int:
    """Liczba stron polskiego PDF: z logu LaTeX-a (make latexpdf), a bez niego z samego pliku przez pypdf."""
    import re
    log = os.path.join(out_dir, "..", "latex", "pl", "konspekty.log")
    try:
        with open(log, encoding="latin-1") as f:
            found = re.findall(r"Output written on konspekty\.pdf \((\d+) pages", f.read())
        if found:
            return int(found[-1])
    except OSError:
        pass
    try:
        from pypdf import PdfReader
        return len(PdfReader(os.path.join(out_dir, "pl", "konspekty.pdf")).pages)
    except Exception:
        return 0


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: generate_landing.py <output_html_dir>", file=sys.stderr)
        return 2
    out_dir = sys.argv[1]
    cycles, meetings = count_outlines(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "zrodla_pl"))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "index.html")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        pages = pdf_pages(out_dir)
        pages_item = (f'<p class="item"><span class="num">{pages}</span><span class="label">stron w&nbsp;PDF</span></p>'
                      if pages else "")
        f.write(HTML.replace("__CYCLES__", str(cycles)).replace("__MEETINGS__", str(meetings)).replace("__PAGES__", pages_item)
                .replace("__PHOTO__", photo_html()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
