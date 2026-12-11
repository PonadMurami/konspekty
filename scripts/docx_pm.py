"""DOCX konspektów w systemie wizualnym Ponad Murami.

  python3 scripts/docx_pm.py reference OUT.docx   – szablon stylów dla pandoc (--reference-doc)
  python3 scripts/docx_pm.py finish PLIK.docx     – logo na okładce i osadzone kroje (Bona Nova, Noto Sans)

Kroje są osadzane, bo mało kto ma Bona Nova i Noto Sans; Word i LibreOffice pokażą je bez instalacji.
Kolory i miary jak w pm.css / latex.sty: papier F5F3EF, czerń 111111, szarość 555555, pomarańcz D9531E.
"""
import os
import re
import subprocess
import sys
import uuid
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
DRUK = os.path.join(HERE, '..', 'shared', 'szablon', 'druk')
NOTO = '/usr/share/fonts/truetype/noto'

# Noto Sans osadzamy pod własną nazwą: Office 365 ma chmurowe „Noto Sans” tylko w odmianie zwykłej
# i wtedy pogrubienia i kursywa (z polskimi literami) składa z innych krojów.
SERIF, SANS = 'Bona Nova', 'Noto Sans PM'
INK, GREY, PAPER, ACCENT = '111111', '555555', 'F5F3EF', 'D9531E'


def fonts(name):
    return f'<w:rFonts w:ascii="{name}" w:hAnsi="{name}" w:cs="{name}" w:eastAsia="{name}"/>'


LABEL_RUN = f'{fonts(SANS)}<w:caps/><w:color w:val="{GREY}"/><w:spacing w:val="30"/><w:sz w:val="15"/><w:szCs w:val="15"/>'
BOX = (f'<w:pBdr><w:top w:val="single" w:sz="4" w:space="8" w:color="{PAPER}"/>'
       f'<w:left w:val="single" w:sz="4" w:space="8" w:color="{PAPER}"/>'
       f'<w:bottom w:val="single" w:sz="4" w:space="8" w:color="{PAPER}"/>'
       f'<w:right w:val="single" w:sz="4" w:space="8" w:color="{PAPER}"/></w:pBdr>'
       f'<w:shd w:val="clear" w:color="auto" w:fill="{PAPER}"/><w:ind w:left="170" w:right="170"/>')
LOUD_BOX = BOX.replace(f'<w:left w:val="single" w:sz="4" w:space="8" w:color="{PAPER}"/>',
                       f'<w:left w:val="single" w:sz="16" w:space="8" w:color="{INK}"/>')


def pstyle(sid, name, ppr='', rpr='', based='Normal', nxt=None, char=False):
    kind = 'character' if char else 'paragraph'
    out = f'<w:style w:type="{kind}" w:customStyle="1" w:styleId="{sid}"><w:name w:val="{name}"/>'
    if based:
        out += f'<w:basedOn w:val="{based}"/>'
    if nxt:
        out += f'<w:next w:val="{nxt}"/>'
    out += '<w:qFormat/>'
    if ppr and not char:
        out += f'<w:pPr>{ppr}</w:pPr>'
    if rpr:
        out += f'<w:rPr>{rpr}</w:rPr>'
    return out + '</w:style>'


def styles():
    heading = lambda lvl, size, ppr, bold=True: pstyle(
        f'Heading{lvl}', f'heading {lvl}', ppr=f'<w:keepNext/><w:keepLines/>{ppr}<w:outlineLvl w:val="{lvl - 1}"/>',
        rpr=f'{fonts(SERIF)}{"<w:b/><w:bCs/>" if bold else ""}<w:color w:val="{INK}"/><w:sz w:val="{size}"/><w:szCs w:val="{size}"/>',
        nxt='BodyText')
    return [
        pstyle('Normal', 'Normal', based=None),
        pstyle('BodyText', 'Body Text', ppr='<w:spacing w:before="0" w:after="140"/>'),
        pstyle('FirstParagraph', 'First Paragraph', based='BodyText', nxt='BodyText'),
        pstyle('Compact', 'Compact', based='BodyText', ppr='<w:spacing w:before="0" w:after="40"/>'),
        pstyle('Title', 'Title', nxt='BodyText',
               ppr=f'<w:keepNext/><w:spacing w:before="2400" w:after="360"/>'
                   f'<w:pBdr><w:bottom w:val="single" w:sz="16" w:space="12" w:color="{INK}"/></w:pBdr>',
               rpr=f'{fonts(SERIF)}<w:color w:val="{INK}"/><w:sz w:val="64"/><w:szCs w:val="64"/>'),
        pstyle('Subtitle', 'Subtitle', based='Title', ppr='<w:spacing w:before="0" w:after="240"/><w:pBdr/>',
               rpr='<w:sz w:val="32"/><w:szCs w:val="32"/>'),
        pstyle('Author', 'Author', ppr='<w:spacing w:before="240" w:after="60"/>', rpr=LABEL_RUN),
        pstyle('Date', 'Date', ppr='<w:spacing w:before="0" w:after="60"/>', rpr=LABEL_RUN),
        heading(1, 52, f'<w:pageBreakBefore/><w:spacing w:before="0" w:after="360"/>'
                       f'<w:pBdr><w:bottom w:val="single" w:sz="16" w:space="10" w:color="{INK}"/></w:pBdr>', bold=False),
        heading(2, 34, f'<w:spacing w:before="480" w:after="200"/>'
                       f'<w:pBdr><w:top w:val="single" w:sz="16" w:space="10" w:color="{INK}"/></w:pBdr>'),
        heading(3, 26, '<w:spacing w:before="320" w:after="120"/>'),
        heading(4, 22, '<w:spacing w:before="240" w:after="80"/>'),
        heading(5, 20, '<w:spacing w:before="200" w:after="60"/>'),
        heading(6, 20, '<w:spacing w:before="200" w:after="60"/>'),
        pstyle('TOCHeading', 'TOC Heading', based='Heading1', rpr=fonts(SERIF)),
        pstyle('BlockText', 'Block Text', based='BodyText', nxt='BodyText',
               ppr=f'<w:pBdr><w:left w:val="single" w:sz="24" w:space="12" w:color="{ACCENT}"/></w:pBdr>'
                   '<w:spacing w:before="120" w:after="120"/><w:ind w:left="567" w:right="284"/>',
               rpr=f'{fonts(SERIF)}<w:sz w:val="24"/><w:szCs w:val="24"/>'),
        pstyle('PMAttribution', 'PM Attribution', based='BlockText', rpr=LABEL_RUN),
        pstyle('DefinitionTerm', 'Definition Term', based='BodyText', nxt='Definition',
               ppr='<w:keepNext/><w:spacing w:before="0" w:after="0"/>', rpr='<w:b/><w:bCs/>'),
        pstyle('Definition', 'Definition', based='BodyText', ppr='<w:ind w:left="360"/>'),
        pstyle('ImageCaption', 'Image Caption', based='BodyText', rpr=f'<w:color w:val="{GREY}"/><w:sz w:val="16"/>'),
        pstyle('PMNote', 'PM Note', based='BodyText', ppr=BOX),
        pstyle('PMNoteLabel', 'PM Note Label', based='PMNote', ppr='<w:keepNext/><w:spacing w:after="60"/>', rpr=LABEL_RUN),
        pstyle('PMWarning', 'PM Warning', based='BodyText', ppr=LOUD_BOX),
        pstyle('PMWarningLabel', 'PM Warning Label', based='PMWarning', ppr='<w:keepNext/><w:spacing w:after="60"/>',
               rpr=LABEL_RUN.replace(GREY, INK)),
        pstyle('PMTags', 'PM Tags', based='BodyText', ppr='<w:spacing w:before="60" w:after="280" w:line="320" w:lineRule="auto"/>'),
        pstyle('PMTagsLabel', 'PM Tags Label', based='DefaultParagraphFont', char=True, rpr=LABEL_RUN),
        pstyle('PMTag', 'PM Tag', based='DefaultParagraphFont', char=True,
               rpr=LABEL_RUN.replace(GREY, INK) + f'<w:shd w:val="clear" w:color="auto" w:fill="{PAPER}"/>'),
        pstyle('Hyperlink', 'Hyperlink', based='DefaultParagraphFont', char=True,
               rpr=f'<w:color w:val="{INK}"/><w:u w:val="single"/>'),
    ]


DEFAULTS = (f'<w:docDefaults><w:rPrDefault><w:rPr>{fonts(SANS)}<w:color w:val="{INK}"/>'
            '<w:sz w:val="20"/><w:szCs w:val="20"/><w:lang w:val="pl-PL"/></w:rPr></w:rPrDefault>'
            '<w:pPrDefault><w:pPr><w:spacing w:after="140" w:line="288" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
            '</w:docDefaults>')

FOOTER = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
          '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
          f'<w:p><w:pPr><w:jc w:val="right"/></w:pPr><w:r><w:rPr><w:color w:val="{GREY}"/><w:sz w:val="15"/></w:rPr>'
          '<w:fldChar w:fldCharType="begin"/></w:r><w:r><w:rPr><w:color w:val="' + GREY + '"/><w:sz w:val="15"/></w:rPr>'
          '<w:instrText xml:space="preserve"> PAGE </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
          '<w:r><w:rPr><w:color w:val="' + GREY + '"/><w:sz w:val="15"/></w:rPr><w:t>1</w:t></w:r>'
          '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')

# A4, marginesy 2,2 cm, numer strony w stopce, okładka bez numeru
SECT = ('<w:sectPr><w:footerReference w:type="default" r:id="rIdPmFooter"/>'
        '<w:pgSz w:w="11906" w:h="16838"/>'
        '<w:pgMar w:top="1247" w:right="1247" w:bottom="1247" w:left="1247" w:header="708" w:footer="567" w:gutter="0"/>'
        '<w:titlePg/></w:sectPr>')


def rewrite_zip(path, changes, additions=()):
    """Przepisuje archiwum: changes – {nazwa: funkcja(bytes)->bytes}, additions – [(nazwa, bytes)]."""
    tmp = path + '.tmp'
    with zipfile.ZipFile(path) as src, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as dst:
        for item in src.infolist():
            data = src.read(item.filename)
            if item.filename in changes:
                data = changes[item.filename](data)
            dst.writestr(item, data)
        for name, data in additions:
            dst.writestr(name, data)
    os.replace(tmp, path)


def sub_text(fn):
    return lambda data: fn(data.decode('utf-8')).encode('utf-8')


def reference(out):
    with open(out, 'wb') as f:
        f.write(subprocess.check_output(['pandoc', '--print-default-data-file', 'reference.docx']))
    ours = styles()
    ids = [re.search(r'w:styleId="([^"]+)"', s).group(1) for s in ours]

    def fix_styles(xml):
        xml = re.sub(r'<w:docDefaults>.*?</w:docDefaults>', DEFAULTS, xml, flags=re.S)
        for sid in ids:
            xml = re.sub(r'<w:style\b[^>]*w:styleId="%s"[^>]*>.*?</w:style>' % sid, '', xml, flags=re.S)
        return xml.replace('</w:styles>', ''.join(ours) + '</w:styles>')

    rewrite_zip(out, {
        'word/styles.xml': sub_text(fix_styles),
        'word/document.xml': sub_text(lambda x: re.sub(r'<w:sectPr\s*/>|<w:sectPr>.*?</w:sectPr>', SECT, x, flags=re.S)),
        'word/_rels/document.xml.rels': sub_text(lambda x: x.replace('</Relationships>', (
            '<Relationship Id="rIdPmFooter" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" '
            'Target="footer1.xml"/></Relationships>'))),
        '[Content_Types].xml': sub_text(lambda x: x.replace('</Types>', (
            '<Override PartName="/word/footer1.xml" '
            'ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/></Types>'))),
    }, [('word/footer1.xml', FOOTER.encode('utf-8'))])


EMBED = [  # (krój, rodzaj, plik)
    (SERIF, 'Regular', os.path.join(DRUK, 'fonts', 'BonaNova-Regular.ttf')),
    (SERIF, 'Bold', os.path.join(DRUK, 'fonts', 'BonaNova-Bold.ttf')),
    (SERIF, 'Italic', os.path.join(DRUK, 'fonts', 'BonaNova-Italic.ttf')),
    (SANS, 'Regular', os.path.join(NOTO, 'NotoSans-Regular.ttf')),
    (SANS, 'Bold', os.path.join(NOTO, 'NotoSans-Bold.ttf')),
    (SANS, 'Italic', os.path.join(NOTO, 'NotoSans-Italic.ttf')),
    (SANS, 'BoldItalic', os.path.join(NOTO, 'NotoSans-BoldItalic.ttf')),
]


def renamed(file: str, family: str, kind: str) -> bytes:
    """Krój z nazwą rodziny zmienioną na `family` (Noto: OFL bez zastrzeżonej nazwy)."""
    import io
    from fontTools.ttLib import TTFont
    font = TTFont(file)
    style = {'Regular': 'Regular', 'Bold': 'Bold', 'Italic': 'Italic', 'BoldItalic': 'Bold Italic'}[kind]
    names = {1: family, 2: style, 4: f'{family} {style}', 6: f'{family}-{style}'.replace(' ', ''),
             16: family, 17: style}
    for record in font['name'].names:
        if record.nameID in names:
            record.string = names[record.nameID]
    out = io.BytesIO()
    font.save(out)
    return out.getvalue()


def obfuscate(font: bytes, guid: str) -> bytes:
    """Zaciemnienie kroju wg ECMA-376 (17.8.1): 32 pierwsze bajty XOR z kluczem z GUID-a czytanym od końca."""
    hexs = guid.strip('{}').replace('-', '')
    key = bytes(int(hexs[i:i + 2], 16) for i in range(len(hexs) - 2, -1, -2))
    head = bytes(b ^ key[i % 16] for i, b in enumerate(font[:32]))
    return head + font[32:]


LOGO_CM = 4.5


def finish(path):
    from PIL import Image
    logo = os.path.join(DRUK, 'pm-logo.png')
    w, h = Image.open(logo).size
    cx = int(LOGO_CM * 360000)
    cy = int(cx * h / w)
    drawing = (
        '<w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr><w:r><w:drawing>'
        f'<wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
        '<wp:docPr id="90001" name="Ponad Murami"/>'
        '<a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
        '<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
        '<pic:nvPicPr><pic:cNvPr id="90001" name="pm-logo.png"/><pic:cNvPicPr/></pic:nvPicPr>'
        '<pic:blipFill><a:blip r:embed="rIdPmLogo"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
        '</wp:inline></w:drawing></w:r></w:p>')

    def add_logo(xml):
        start = xml.index('<w:body>') + len('<w:body>')
        return xml[:start] + drawing + xml[start:]

    families, rels, additions = {}, [], [('word/media/pm-logo.png', open(logo, 'rb').read())]
    for n, (family, kind, file) in enumerate(EMBED, 1):
        guid = '{%s}' % str(uuid.uuid4()).upper()
        rid = f'rIdPmFont{n}'
        data = renamed(file, family, kind) if family != SERIF else open(file, 'rb').read()
        additions.append((f'word/fonts/pm-font{n}.odttf', obfuscate(data, guid)))
        rels.append(f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/font" '
                    f'Target="fonts/pm-font{n}.odttf"/>')
        families.setdefault(family, []).append(f'<w:embed{kind} r:id="{rid}" w:fontKey="{guid}"/>')
    font_xml = ''.join(f'<w:font w:name="{family}"><w:charset w:val="00"/><w:family w:val="auto"/>'
                       f'<w:pitch w:val="variable"/>{"".join(embeds)}</w:font>' for family, embeds in families.items())
    additions.append(('word/_rels/fontTable.xml.rels', (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        + ''.join(rels) + '</Relationships>').encode('utf-8')))

    def font_table(xml):
        for family in families:
            xml = re.sub(r'<w:font w:name="%s">.*?</w:font>' % re.escape(family), '', xml, flags=re.S)
        if 'xmlns:r=' not in xml[:400]:
            xml = xml.replace('<w:fonts ', '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', 1)
        return xml.replace('</w:fonts>', font_xml + '</w:fonts>')

    def content_types(xml):
        extra = ''
        if 'Extension="odttf"' not in xml:
            extra += '<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/>'
        if 'Extension="png"' not in xml:
            extra += '<Default Extension="png" ContentType="image/png"/>'
        return xml.replace('</Types>', extra + '</Types>')

    def settings(xml):
        xml = xml.replace('<w:embedSystemFonts />', '').replace('<w:embedSystemFonts/>', '')
        return re.sub(r'(<w:zoom[^>]*/>)', r'\1<w:embedTrueTypeFonts/>', xml, count=1)

    rewrite_zip(path, {
        'word/document.xml': sub_text(add_logo),
        'word/_rels/document.xml.rels': sub_text(lambda x: x.replace('</Relationships>', (
            '<Relationship Id="rIdPmLogo" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" '
            'Target="media/pm-logo.png"/></Relationships>'))),
        'word/fontTable.xml': sub_text(font_table),
        'word/settings.xml': sub_text(settings),
        '[Content_Types].xml': sub_text(content_types),
    }, additions)


if __name__ == '__main__':
    command, target = sys.argv[1], sys.argv[2]
    {'reference': reference, 'finish': finish}[command](target)
