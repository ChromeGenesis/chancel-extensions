# Rhema extension registry

Content for the clean Rhema app. Rhema ships only a metadata-only song catalog
(titles and artists). These extensions supply the text.

**Live registry:** `https://rhema-extensions.web.app`

## Use it

1. Open Rhema → Settings → Extensions.
2. Add `https://rhema-extensions.web.app` (or the full `/registry.json` URL).
3. Install **Rhema Lyrics** and **Rhema Public Domain Bible**.
4. Enable them. Content is downloaded once into Rhema's local SQLite cache;
   after that it works offline.

## What is in this repo

- `content/*.json` — the actual data (lyrics, Bible verses). Plain records.
- `extensions/*.json` — tiny package descriptors pointing at a content URL.
- `registry.json` — list of packages with their URLs and sha256 checksums.
- `public/` — copy of those files for Firebase Hosting.
- `scripts/update_checksums.py` — regenerates checksums and `public/`.

Rhema never reads the JSON at runtime after install. It downloads once and
builds a local SQLite cache with FTS indexes.

## Add your own extension

1. Put your content JSON in `content/`, e.g. `content/my-songs.json`.
2. Copy `extensions/lyrics.json` to `extensions/my-songs.json` and edit:
   - `manifest.id`, `name`, `capabilities`
   - `source.url` → `https://rhema-extensions.web.app/content/my-songs.json`
   - `source.version` → `1` (bump this when content changes)
3. Run `python3 scripts/update_checksums.py`.
4. Open a pull request.

Package limits: 256 KB. Content limit: 64 MB. Suggested max 20,000 songs per
extension. Full author guide: `docs/EXTENSIONS.md` in the main Rhema repo.

## Host your own copy

Everything is static files — no server code.

1. Create a Firebase project at https://console.firebase.google.com/
   (Spark plan needs no payment method).
2. Enable **Hosting** in that project.
3. Edit `.firebaserc` to your project id.
4. Set your URL and regenerate everything:

   ```bash
   export RHEMA_EXTENSIONS_BASE_URL="https://YOUR-PROJECT.web.app"
   python3 scripts/update_checksums.py
   ```

5. Deploy:

   ```bash
   firebase deploy --only hosting
   ```

6. Share `https://YOUR-PROJECT.web.app` as the registry URL in Rhema.

Changing content later: edit the file, bump `source.version`, run the script,
deploy again. Users re-download once because the version changed.
