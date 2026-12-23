import datetime
import json

DOMAIN = "joehardysr.github." + "io"
ROOT = "https://" + DOMAIN
VOL1 = ROOT + "/melodic-sequences-major-scale/"
COVER = VOL1 + "images/ms1frontcover.png"
SCHEMA = "https://schema." + "org"
SITEMAP_NS = "http://www.sitemaps." + "org/schemas/sitemap/0.9"
TODAY = datetime.date.today().isoformat()

graph = {
    "@context": SCHEMA,
    "@graph": [
        {
            "@type": "WebSite",
            "@id": ROOT + "/#website",
            "url": ROOT + "/",
            "name": "Joseph Hardy — Melodic Sequences & Music Theory",
            "publisher": {"@id": ROOT + "/#person"},
        },
        {
            "@type": "Person",
            "@id": ROOT + "/#person",
            "name": "Joseph Hardy",
            "url": ROOT + "/",
            "knowsAbout": [
                "Music Theory",
                "Melodic Sequences",
                "Scales and Modes",
                "Harmony",
                "Chord-Scales",
                "Scale Formulas",
                "Interval Vectors",
                "Ear Training",
                "Solfege",
                "Improvisation",
            ],
            "description": (
                "Musician and author applying philosophical and mathematical rigor to "
                "music pedagogy, specializing in combinatorial reference manuals on "
                "melodic sequences, scales, modes, and harmony."
            ),
        },
        {
            "@type": "BookSeries",
            "@id": ROOT + "/#series",
            "name": "Melodic Sequences",
            "author": {"@id": ROOT + "/#person"},
            "genre": "Music Theory & Pedagogy",
            "description": (
                "A systematic, instrument-agnostic series mapping two-, three-, and "
                "four-note melodic cells and chromatic chord-tone approaches across scales, "
                "paired with mirror inversions, scale degrees, and solfege."
            ),
        },
        {
            "@type": "Book",
            "@id": VOL1 + "#book",
            "name": "Melodic Sequences (Volume 1): The Major Scale",
            "isPartOf": {"@id": ROOT + "/#series"},
            "author": {"@id": ROOT + "/#person"},
            "url": VOL1,
            "image": COVER,
            "inLanguage": "en",
            "description": (
                "Reference manual containing 184 exercises for the Major (Ionian) scale "
                "(formula 1-2-3-4-5-6-7, step pattern W-W-H-W-W-W-H, interval vector <254361>): "
                "Sections 1-14 cover diatonic sequences and Sections 15-20 cover chromatic "
                "sequences emphasizing chord-tones (roots, thirds, fifths, and sevenths) in "
                "treble and bass clefs."
            ),
            "workExample": [
                {"@type": "Book", "bookFormat": SCHEMA + "/Hardcover", "isbn": "979-8148263029"},
                {"@type": "Book", "bookFormat": SCHEMA + "/Paperback", "isbn": "978-1790579990"},
                {"@type": "Book", "bookFormat": SCHEMA + "/EBook", "identifier": "ASIN:B07PX1L86S"},
            ],
        },
    ],
}

head_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Melodic Sequences Series — Joseph Hardy</title>
  <meta name="description" content="Official catalog of author and musician Joseph Hardy. Combinatorial reference manuals on melodic sequences, scales, modes, harmony, chord-scales, scale formulas, and interval vectors, featuring Melodic Sequences (Volume 1): The Major Scale (184 diatonic and chromatic exercises across Sections 1-14 and 15-20 in treble and bass clefs).">
  <meta name="author" content="Joseph Hardy">
  <meta name="keywords" content="Joseph Hardy, Melodic Sequences, Scales, Modes, Harmony, Chord-Scales, Scale Formulas, Interval Vectors, Music Theory, Ear Training, Solfege, Improvisation, Computer Science">
  <link rel="canonical" href="{ROOT}/">
  <meta property="og:title" content="Melodic Sequences Series — Joseph Hardy">
  <meta property="og:description" content="Systematic reference manuals on melodic sequences, scales, modes, harmony, and chord-scales for vocalists and instrumentalists.">
  <meta property="og:url" content="{ROOT}/">
  <meta property="og:image" content="{COVER}">
  <meta property="og:type" content="website">
  <script type="application/ld+json">
{json.dumps(graph, indent=2)}
  </script>
"""

with open("index.html", "r", encoding="utf-8") as f:
    existing = f.read()

body_from_style = existing[existing.index("<style>"):]
with open("index.html", "w", encoding="utf-8") as f:
    f.write(head_html + "  " + body_from_style)

with open("robots.txt", "w", encoding="utf-8") as f:
    f.write(f"User-agent: *\nAllow: /\nSitemap: {ROOT}/sitemap.xml\n")

with open("sitemap.xml", "w", encoding="utf-8") as f:
    f.write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="{SITEMAP_NS}">\n'
        f'  <url><loc>{ROOT}/</loc><lastmod>{TODAY}</lastmod><priority>1.0</priority></url>\n'
        f'  <url><loc>{VOL1}</loc><lastmod>{TODAY}</lastmod><priority>0.9</priority></url>\n'
        f'</urlset>\n'
    )

print("Generated index.html, robots.txt, and sitemap.xml cleanly.")
