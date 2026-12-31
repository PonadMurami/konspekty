from docutils import nodes
import sphinx.writers.html
import sphinx.writers.latex
import json
import hashlib
import os

# Do PDF-a (A5) i EPUB-a (z niego DOCX) zdjęcia nie muszą mieć 5000 px — zmniejszamy kopie w katalogu wyjściowym.
PRINT_IMAGE_MAX_PX = 2000
PRINT_JPEG_QUALITY = 90

BaseTranslatorHtml = sphinx.writers.html.HTMLTranslator
BaseTranslatorLatex = sphinx.writers.latex.LaTeXTranslator

WEB_ONLY_FOLDERS = ['narzedzia', 'tools', 'herramientas', 'ferramentas', 'outils']
SUPPORTED_LANGUAGES = ['pl', 'en', 'es', 'pt', 'fr']


def _normalize_lang_code(lang: str) -> str:
    """Map Sphinx locale codes to the repository language slugs."""
    normalized = (lang or "en").lower().replace("-", "_")
    if normalized in SUPPORTED_LANGUAGES:
        return normalized

    base_lang = normalized.split("_", 1)[0]
    if base_lang in SUPPORTED_LANGUAGES:
        return base_lang

    return normalized

class CustomHTMLTranslator(BaseTranslatorHtml):

    def visit_Text(self, text):
        str_text = self.encode(text.astext())
        if '~' in str_text:
            self.body.append(str_text.replace('~', '&nbsp;'))
        else:
            return BaseTranslatorHtml.visit_Text(self, text)


class CustomLatexTranslator(BaseTranslatorLatex):

    def visit_Text(self, node):
        text = self.encode(node.astext())

        if '\\textasciitilde{}' in text:
            text = text.replace('\\textasciitilde{}', '~')

        self.body.append(text)


    def visit_attribution(self, node):
        self.body.append('\n\\pmattribution{')

    def depart_attribution(self, node):
        self.body.append('}\n')

    # tagi: „Tagi:” jako etykieta, każdy tag w polu, bez przecinków i linków
    def visit_paragraph(self, node):
        if 'tags' not in node.get('classes', []):
            return BaseTranslatorLatex.visit_paragraph(self, node)
        parts = []
        for i, child in enumerate(node.children):
            if isinstance(child, nodes.Element) and 'tags-sep-badge' in child.get('classes', []):
                continue
            text = child.astext().strip().strip(',').strip()
            if text:
                text = self.encode(text).replace('\\textasciitilde{}', '~')
                parts.append('\\%s{%s}' % ('pmtagsintro' if i == 0 else 'pmtag', text))
        self.body.append('\n\\begin{pmtags}%s\\end{pmtags}\n' % ''.join(parts))
        raise nodes.SkipNode


MONTHS = {
    'pl': ['Styczeń', 'Luty', 'Marzec', 'Kwiecień', 'Maj', 'Czerwiec', 'Lipiec', 'Sierpień', 'Wrzesień',
           'Październik', 'Listopad', 'Grudzień'],
    'en': ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October',
           'November', 'December'],
    'es': ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 'Julio', 'Agosto', 'Septiembre', 'Octubre',
           'Noviembre', 'Diciembre'],
    'pt': ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho', 'Julho', 'Agosto', 'Setembro', 'Outubro',
           'Novembro', 'Dezembro'],
    'fr': ['Janvier', 'Février', 'Mars', 'Avril', 'Mai', 'Juin', 'Juillet', 'Août', 'Septembre', 'Octobre',
           'Novembre', 'Décembre'],
}


def build_month(lang: str) -> str:
    """Miesiąc i rok budowania (na okładkę PDF-a), np. „Grudzień 2026”."""
    import datetime
    today = datetime.date.today()
    return f"{MONTHS[_normalize_lang_code(lang)][today.month - 1]} {today.year}"


DRUK_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'druk')


def latex_settings() -> dict:
    """Wspólne ustawienia PDF-a dla wszystkich języków (wygląd w latex.sty)."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'latex.sty'), encoding='utf-8') as f:
        preamble = f.read()
    fonts = os.path.join(DRUK_DIR, 'fonts')
    return {
        'latex_engine': 'xelatex',
        'latex_elements': {
            'papersize': 'a5paper',
            'pointsize': '10pt',
            'extraclassoptions': 'openany,twoside',  # książka: strony parzyste i nieparzyste, rozdział od dowolnej
            'fncychap': '',
            'fontpkg': r'''
\setmainfont{Noto Sans}
\setsansfont{Noto Sans}
\newfontfamily\pmserif{BonaNova}[Path=./, Extension=.ttf, UprightFont=*-Regular, BoldFont=*-Bold, ItalicFont=*-Italic]
''',
            'sphinxsetup': 'TitleColor={HTML}{111111}, InnerLinkColor={HTML}{111111}, '
                           'OuterLinkColor={HTML}{111111}, VerbatimColor={HTML}{F5F3EF}, '
                           'VerbatimBorderColor={HTML}{F5F3EF}',
            'geometry': '\\usepackage[top=16mm,bottom=22mm,inner=20mm,outer=15mm,footskip=11mm]{geometry}',
            'maketitle': '\\pmcover',
            'atendofbody': '\\pmbackcover',
            'printindex': '',  # indeks byłby za tylną okładką
            'preamble': preamble,
        },
        'latex_additional_files': [os.path.join(DRUK_DIR, 'pm-logo.pdf'), os.path.join(DRUK_DIR, 'pm-okladka.jpg')] + [
            os.path.join(fonts, name) for name in ('BonaNova-Regular.ttf', 'BonaNova-Bold.ttf', 'BonaNova-Italic.ttf')],
    }


def _docname_to_url(baseurl: str, docname: str) -> str:
    """Convert a Sphinx docname (pagename) to a public URL.

    We intentionally canonicalize *index* documents to directory URLs because
    Apache rules remove explicit `index.html` requests.
    """
    if not baseurl.endswith("/"):
        baseurl = baseurl + "/"

    if docname == "index":
        return baseurl
    if docname.endswith("/index"):
        # keep trailing slash
        return baseurl + docname[: -len("index")]
    return baseurl + docname + ".html"


def _site_baseurl(app) -> str:
    baseurl = getattr(app.config, "html_baseurl", "") or ""
    return baseurl if baseurl.endswith("/") else baseurl + "/"


def _lang_baseurl(site_baseurl: str, lang: str) -> str:
    if not site_baseurl.endswith("/"):
        site_baseurl = site_baseurl + "/"
    return site_baseurl + f"{lang}/"


def _load_i18n_map(app) -> dict:
    """
    Load the i18n map.
    Returns a dictionary mapping "lang:pagename" to the full entry object.
    e.g. "pl:foo/bar" -> {"id": "...", "pl": "foo/bar", "en": "..."}
    """
    # Cache on env across pages within a build.
    cached = getattr(app.env, "_i18n_map_cache", None)
    if cached is not None:
        return cached

    # Default: repo-root relative to confdir (zrodla_pl/ or zrodla_en/)
    map_path = os.environ.get("I18N_MAP_FILE")
    if not map_path:
        map_path = os.path.abspath(os.path.join(app.confdir, "..", "i18n-map.json"))

    lookup = {}
    try:
        if os.path.exists(map_path):
            with open(map_path, "r", encoding="utf-8") as f:
                entries = json.load(f)
                
            # Allow for both list (new format) and dict (old format, fallback)
            if isinstance(entries, list):
                for entry in entries:
                    for lang in SUPPORTED_LANGUAGES:
                        if lang in entry:
                            key = f"{lang}:{entry[lang]}"
                            lookup[key] = entry
            elif isinstance(entries, dict):
                # Legacy format fallback
                for key, val in entries.items():
                    # Create a dummy entry for lookup
                    # key "pl:foo" -> val "en:bar"
                    # We can't easily reconstruct the full object but we can try basic mapping
                    lookup[key] = {"_legacy_target": val}

    except Exception:
        # Be resilient: never break a build because of mapping issues.
        lookup = {}

    app.env._i18n_map_cache = lookup
    return lookup


# Strony, których nie ma w mapie tłumaczeń, a które są w każdym języku: same w sobie albo pod nazwą katalogu tagów.
SAME_IN_EVERY_LANGUAGE = {"index", "search", "genindex"}
TAG_DIRS = {"pl": "tag", "en": "tag", "es": "etiqueta", "pt": "etiqueta", "fr": "etiquette"}


def _find_translation(app, current_lang: str, target_lang: str, pagename: str):
    """Nazwa tej strony w innym języku albo None, gdy jej tam nie ma. Tagi każdy język ma własne."""
    if target_lang == current_lang or pagename in SAME_IN_EVERY_LANGUAGE:
        return pagename
    if pagename == f"{TAG_DIRS[current_lang]}/tagsindex":
        return f"{TAG_DIRS[target_lang]}/tagsindex"
    entry = _load_i18n_map(app).get(f"{current_lang}:{pagename}", {})
    return entry.get(target_lang)


def _pm_css_version() -> str:
    """Skrót treści pm.css: po zmianie wyglądu przeglądarka pobiera nowy plik, zamiast brać stary z pamięci."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sphinx_rtd_theme", "static", "pm", "pm.css")
    with open(path, "rb") as f:
        return hashlib.md5(f.read().replace(b"\r\n", b"\n")).hexdigest()[:8]


PM_CSS_VERSION = _pm_css_version()


def add_i18n_context(app, pagename, templatename, context, doctree):
    current_lang = _normalize_lang_code(app.config.language or "en")
    # szablony porównują język z katalogiem strony (pt), a Sphinx podaje swój kod (pt_BR)
    context["language"] = current_lang
    context["pm_css_version"] = PM_CSS_VERSION

    site_baseurl = _site_baseurl(app)
    current_lang_baseurl = _lang_baseurl(site_baseurl, current_lang)
    canonical_url = _docname_to_url(current_lang_baseurl, pagename)

    context["canonical_url"] = canonical_url
    
    hreflang_links = []
    lang_switch_urls = {}

    # Add x-default (landing page)
    hreflang_links.append(("x-default", site_baseurl))

    for lang in SUPPORTED_LANGUAGES:
        target_docname = _find_translation(app, current_lang, lang, pagename)
        lang_baseurl = _lang_baseurl(site_baseurl, lang)
        if target_docname is None:
            # przełącznik prowadzi wtedy na początek, a wyszukiwarki nie dostają adresu, którego nie ma
            lang_switch_urls[lang] = lang_baseurl
            continue
        url = _docname_to_url(lang_baseurl, target_docname)
        hreflang_links.append((lang, url))
        lang_switch_urls[lang] = url

    context["hreflang_links"] = hreflang_links
    context["lang_switch_urls"] = lang_switch_urls
    
    # Deprecated but kept for compatibility if needed (though we should update template)
    # Pick 'en' or 'pl' as the toggle target for old templates if they exist
    other_lang = "en" if current_lang == "pl" else "pl"
    context["lang_switch_url"] = lang_switch_urls.get(other_lang, site_baseurl)
    context["lang_switch_lang"] = other_lang


def _shrink_image(path: str) -> None:
    try:
        from PIL import Image
    except ImportError:  # obraz bez Pillow: zostają oryginały
        return
    ext = os.path.splitext(path)[1].lower()
    if ext not in ('.jpg', '.jpeg', '.png') or not os.path.isfile(path):
        return
    before = os.path.getsize(path)
    with Image.open(path) as im:
        im.load()
        if max(im.size) > PRINT_IMAGE_MAX_PX:
            im.thumbnail((PRINT_IMAGE_MAX_PX, PRINT_IMAGE_MAX_PX), Image.LANCZOS)
        elif before < 400_000:
            return
        if ext == '.png':
            im.save(path + '.tmp', 'PNG', optimize=True)
        else:
            im.convert('RGB').save(path + '.tmp', 'JPEG', quality=PRINT_JPEG_QUALITY, optimize=True, progressive=True)
    if os.path.getsize(path + '.tmp') < before:
        os.replace(path + '.tmp', path)
    else:
        os.remove(path + '.tmp')


def _shrink_copied_images(app):
    builder = app.builder
    if builder.name not in ('latex', 'epub'):
        return
    original = builder.copy_image_files

    def copy_and_shrink(*args, **kwargs):
        original(*args, **kwargs)
        target = os.path.join(builder.outdir, getattr(builder, 'imagedir', '') or '')
        for name in builder.images.values():
            _shrink_image(os.path.join(target, name))

    builder.copy_image_files = copy_and_shrink


def _skip_web_only_pages(app):
    """Strony z menu „Narzędzia” są tylko w wersji www: nie ma ich w PDF, EPUB, MOBI ani DOCX."""
    if app.builder.name != "html":
        app.config.exclude_patterns = [*app.config.exclude_patterns, *(f"{folder}/*" for folder in WEB_ONLY_FOLDERS)]


def setup(app):
    app.connect("builder-inited", _skip_web_only_pages)
    app.connect("builder-inited", _shrink_copied_images)
    app.connect("html-page-context", add_i18n_context)

    app.set_translator('html', CustomHTMLTranslator)
    app.set_translator('epub', CustomHTMLTranslator)
    app.set_translator('singlehtml', CustomHTMLTranslator)
    app.set_translator('latex', CustomLatexTranslator)
