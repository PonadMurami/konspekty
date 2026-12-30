<p align="center">
  <a href="https://konspekty.ponadmurami.pl/en/"><img src="shared/szablon/sphinx_rtd_theme/static/pm/og.jpg" alt="Ponad Murami: a participant writes Hebrew letters on an exercise sheet" width="840"></a>
</p>

<h1 align="center">Small group meeting outlines</h1>

<p align="center">
  Ready-to-use formation meetings: aims, questions, texts and methods for the leader.<br>
  126 outlines in 39 series, free, in five languages.
</p>

<p align="center">
  <a href="https://konspekty.ponadmurami.pl/en/"><b>Read online</b></a> ·
  <a href="#read-and-download">Download</a> ·
  <a href="#found-a-mistake">Report a mistake</a> ·
  <a href="https://ponadmurami.pl/">Ponad Murami</a>
</p>

---

For more than 20 years the Ponad Murami community ("Above the Walls") from Poland has been preparing retreats and meetings for small groups. This repository holds the texts of those meetings, so that other leaders can use them, adapt them and find inspiration in them.

## Read and download

| Language | Website | Print | E-reader | Kindle | Edit |
|---|---|---|---|---|---|
| **Polski** | [Read online](https://konspekty.ponadmurami.pl/pl/) | [PDF](https://konspekty.ponadmurami.pl/pl/konspekty.pdf) | [EPUB](https://konspekty.ponadmurami.pl/pl/konspekty.epub) | [MOBI](https://konspekty.ponadmurami.pl/pl/konspekty.mobi) | [DOCX](https://konspekty.ponadmurami.pl/pl/konspekty.docx) |
| **English** | [Read online](https://konspekty.ponadmurami.pl/en/) | [PDF](https://konspekty.ponadmurami.pl/en/konspekty.pdf) | [EPUB](https://konspekty.ponadmurami.pl/en/konspekty.epub) | [MOBI](https://konspekty.ponadmurami.pl/en/konspekty.mobi) | [DOCX](https://konspekty.ponadmurami.pl/en/konspekty.docx) |
| **Español** | [Read online](https://konspekty.ponadmurami.pl/es/) | [PDF](https://konspekty.ponadmurami.pl/es/konspekty.pdf) | [EPUB](https://konspekty.ponadmurami.pl/es/konspekty.epub) | [MOBI](https://konspekty.ponadmurami.pl/es/konspekty.mobi) | [DOCX](https://konspekty.ponadmurami.pl/es/konspekty.docx) |
| **Português** | [Read online](https://konspekty.ponadmurami.pl/pt/) | [PDF](https://konspekty.ponadmurami.pl/pt/konspekty.pdf) | [EPUB](https://konspekty.ponadmurami.pl/pt/konspekty.epub) | [MOBI](https://konspekty.ponadmurami.pl/pt/konspekty.mobi) | [DOCX](https://konspekty.ponadmurami.pl/pt/konspekty.docx) |
| **Français** | [Read online](https://konspekty.ponadmurami.pl/fr/) | [PDF](https://konspekty.ponadmurami.pl/fr/konspekty.pdf) | [EPUB](https://konspekty.ponadmurami.pl/fr/konspekty.epub) | [MOBI](https://konspekty.ponadmurami.pl/fr/konspekty.mobi) | [DOCX](https://konspekty.ponadmurami.pl/fr/konspekty.docx) |

## How we prepare them

We prepare our outlines with a tool of our own: **[Scriptorium – search the Bible, the Church Fathers and Church documents](https://scriptorium.ponadmurami.pl/en)**. Ask in your own words, and it finds fitting passages and opens them in their full text. Free, with no account.

## Found a mistake?

- **In a text or a translation:** [open an issue](https://github.com/PonadMurami/konspekty/issues/new) with the page address and the sentence. You can write in any of the five languages.
- **You already have a correction:** edit the `.rst` file and send a pull request.

## For developers

The texts are written in reStructuredText and built with [Sphinx](https://www.sphinx-doc.org/).

| Folder | What is inside |
|---|---|
| `zrodla_pl`, `zrodla_en`, `zrodla_es`, `zrodla_pt`, `zrodla_fr` | the outlines in each language |
| `shared/szablon` | the look of the website, PDF and e-books |
| `scripts` | the start page, the sitemap and helpers for the DOCX and MOBI files |

<details>
<summary><b>Build it yourself</b></summary>

<br>

You need Docker. The first build of the image takes a while, because it includes LaTeX and Calibre.

```bash
docker-compose build
docker-compose run --rm konspekty bash

# inside the container
make html      # the website only
make release   # website, PDF, EPUB, MOBI and DOCX
```

The result is in `zbudowane/html`.

</details>
