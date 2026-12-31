# Shant Kumar Sharma: personal website

A small site for GitHub Pages. No build step.

| File | What it holds |
|---|---|
| `index.html` | Home: about him and his journey |
| `photos.html` | Photo gallery, and the stories behind some pictures |
| `work.html` | His work and stories from the field |
| `water.js` | The interactive drawings in Water for Amarwara, on the work page |
| `content.js` | Photo list, work stories and contact links |
| `style.css`, `site.js` | Design and behaviour shared by every page |

- **Stories:** add entries to `stories` in `content.js`. They appear on the His work page.
- **Photos:** pictures are WebP files. Put the full picture in `images/`, a small copy with the same name in `images/thumbs/`, and add a line in `content.js`.

The typeface is Anek Latin, used under the licence in `fonts/LICENSE.txt`.

## Languages
English is the default. The Hindi pages are in `hi/`, and share the design, photos and photo list with the English pages.
When you change text in an English page, change the same line in the Hindi page too. Hindi photo captions are in `hi/content.js`.

After changing `style.css`, `site.js` or a `content.js` file, change the `?v=` number after its name in every page so that browsers fetch the new copy.
