# Rhema extensions

Content for the clean Rhema app. Rhema itself ships only a metadata-only song
catalog (titles and artists). These extensions supply the text.

## Use

1. Open Rhema → Settings → Extensions.
2. Add this registry URL:

   `https://raw.githubusercontent.com/ChromeGenesis/rhema-extensions/main/registry.json`

3. Install **Rhema Lyrics** to fill lyrics for the bundled catalog, and
   **Rhema Public Domain Bible** for KJV/ASV translations.
4. Enable them. Content is downloaded once into Rhema's local cache; after
   that it works offline.

## What is here

- `registry.json` — list of packages, their URLs and sha256 checksums.
- `extensions/*.json` — small package descriptors pointing at content.
- `content/lyrics.json` — lyrics matched to the bundled song catalog by title and artist.
- `content/scripture.json` — public-domain KJV and ASV verses.

## Add your own extension

1. Put your content JSON in `content/`.
2. Add a package descriptor in `extensions/` with a `source` pointing at the raw content URL.
3. Run `python3 scripts/update_checksums.py`.
4. Open a pull request.

See the full author guide in the main repo: `docs/EXTENSIONS.md`.

## Notes

Files are served through GitHub raw URLs — no server to run. Each package
carries a sha256 of its content, and the registry carries a sha256 of each
package, so Rhema verifies both before using anything.
