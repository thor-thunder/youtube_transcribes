# YOUTUBE_WISDOM

Syntheses of a 55-video playlist, each distilled to a 60/40 structure —
60 % macro architecture, 40 % micro tactics — plus a reasoning framework
derived from reading the whole corpus as an agent would read it.

## Contents

| Path | What it is |
|---|---|
| `00 - PLAYLIST_WISDOM_INDEX.md` | Index of all 55 documents with thematic grouping |
| `01 … 55` | One synthesis per video |
| `AGI_FRAMEWORK/` | Framework derived from the corpus — see below |
| `offline/wisdom-archive.html` | Single-file offline reader, all 60 documents |
| `offline/build_reader.py` | Regenerates the reader from the markdown |

## Reading offline on a phone

`offline/wisdom-archive.html` is one self-contained file. Everything — all 60
documents, the search index, the styling — is inside it. Open it once and it
works with no connection; only the webfonts come from the network, and they
fall back cleanly without it.

Get it onto a phone by any of:

- **Download from the repo** — open the file on GitHub, hit *Raw*, then *Share
  → Save to Files* (iOS) or the download prompt (Android). Open it from your
  files app.
- **Email or message it to yourself** as an attachment.
- **Add to Home Screen** from the browser share menu after opening it, so it
  behaves like an app.

In the reader: `☰` opens the index, the search box filters across the full text
of every document, the chips filter by theme, `A−`/`A+` set text size, and `◑`
toggles light and dark. It remembers your place, your text size, and your theme
between sessions. On a keyboard, `j`/`k` move between documents and `/` jumps
to search.

### Rebuilding

After editing or adding any markdown:

```bash
python3 offline/build_reader.py
```

No dependencies beyond the standard library. New files are picked up
automatically if they follow the `NN - Title.md` naming pattern.

## The derived framework

`AGI_FRAMEWORK/` contains a reasoning architecture built from the corpus. Its
starting point is that five unrelated fields represented in this playlist —
quantum mechanics, statistical mechanics, Markov theory, computational
neuroscience, and agent harness engineering — independently converge on the
same architectural claim about where intelligence in a system actually lives.

| File | Contents |
|---|---|
| `00 - THE AMPLITUDE HARNESS.md` | The architecture, and an honest statement of what it does and does not claim |
| `01 - QUANTUM MATH CORE.md` | The mathematics, with a worked example that inverts a diagnosis |
| `02 - PROMPT INJECTS.md` | Eight composable system-prompt modules implementing it |
| `03 - SOURCE MAP.md` | Every source document, its contribution, and why 15 of them were deliberately excluded |

Start with `00`. It states up front what this is not, which is the part most
worth reading before the rest.
