# Shant Kumar Sharma: personal website

A small site for GitHub Pages. No build step.

| File | What it holds |
|---|---|
| `index.html` | Home |
| `about.html` | His life, career timeline and education |
| `photos.html` | Photo gallery, and the stories behind some pictures |
| `work.html` | His work and the story library |
| `amarwara.html` | The interactive chapter Water for Amarwara |
| `stories/` | One page per story (built, do not edit by hand) |
| `library.js` | Search, filters and covers for the story library |
| `water.js` | The interactive drawings in Water for Amarwara, on the work page |
| `content.js` | Photo list, work stories and contact links |
| `style.css`, `site.js` | Design and behaviour shared by every page |

- **Photos:** pictures are WebP files. Put the full picture in `images/`, a small copy with the same name in `images/thumbs/`, and add a line in `content.js`.

The typeface is Anek Latin, used under the licence in `fonts/LICENSE.txt`.

## Languages
English is the default. The Hindi pages are in `hi/`, and share the design, photos and photo list with the English pages.
When you change text in an English page, change the same line in the Hindi page too. Hindi photo captions are in `hi/content.js`.

After changing `style.css`, `site.js` or a `content.js` file, change the `?v=` number after its name in every page so that browsers fetch the new copy.

## Adding a story
1. Copy a file in `stories/source/` and give it a short name, such as `a-night-in-mandla.md`.
2. Fill in the details at the top, then the text under `## English` and `## Hindi`. Leave a blank line between paragraphs.
3. Run `python3 tools/build.py`. It makes the story's pages in both languages and updates the library.

The last theme in the list sets the cover colour. `themes` must come from `stories/themes.json`, where new themes can be added. `area` is the place used for filtering, `place` is the full wording.

Leave `year` out if it is not known. The story is then shown without a year.

`news: name, name` lists published reports to show under the story. Each report is an entry in `stories/news.json` with its date, a short summary in our own words, the publisher and the link. Only add a report you have opened and read, and keep its real date.

Every story follows the same shape. In the details, `problem`, `action` and `change` make the summary at the top. In the text:
- `### Heading` starts a new part, and the first paragraph is shown larger
- `> A short line` becomes a full-width standout line (write it as narration; do not present it as a quotation)
- `!! Title | text` makes a background note
- `[photo: name.webp | description | caption]` places a photo, and `[scene]` the drawing named in `scene`

`art: name.webp` shows a drawing from `images/art/` (small copy in `images/thumbs/art/`) as the opening and cover, marked as an illustration. A real `photo` replaces it on the cover.

AI-generated pictures go in `images/ai/` and are placed with `[photo: ai/name.webp | ...]`. They are labelled on the picture automatically; say so in the caption too. Keep them out of the photo gallery, which holds real photographs only.

Optional: `photo: name.webp` (with a small copy in `images/thumbs/`), `photo_alt`, `photo_caption`. Any field can have a Hindi version ending in `_hi`.
