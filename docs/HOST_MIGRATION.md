# Host migration: chancel-extensions.web.app → chancel-extensions.web.app

The GitHub repo is now `ChromeGenesis/chancel-extensions`, and the packages are
Chancel-branded (`chancel-lyrics`, `chancel-scripture`,
`chancel-other-translations`). The **hosting domain is still the old one**
because Firebase project IDs are immutable (`rhema-extensions`) and the CLI
session was expired when the rename happened.

Nothing here has been deployed. The live `public/` files still point at the
old host so current installs keep working.

## Run when Firebase auth is available

1. Reauthenticate:

   ```bash
   firebase login --reauth
   ```

2. Create a second hosting site in the same Firebase project (the project ID
   cannot be renamed):

   ```bash
   firebase hosting:sites:create chancel-extensions --project rhema-extensions
   ```

3. Prepare config and checksums (rewrites `.firebaserc`, `firebase.json`,
   README, registry and `public/`):

   ```bash
   python3 scripts/migrate_host.py
   ```

4. Deploy only the new site — leave the old site live as rollback:

   ```bash
   firebase deploy --only hosting:chancel-extensions
   ```

5. Verify:

   ```bash
   curl -fsSL https://chancel-extensions.web.app/registry.json | head
   ```

6. In the Chancel repo, update the registry URL in `README.md`,
   `docs/EXTENSIONS.md` and any docs/examples, then reinstall the renamed
   extensions in the app (the IDs changed, so they install as new packages).

7. Once installs are confirmed, the old site can be retired later:

   ```bash
   firebase hosting:sites:delete rhema-extensions --project rhema-extensions
   ```

## Why not just rename the Firebase project?

Firebase project IDs are permanent. A new project would mean a new hosting
site, new config, and re-uploading everything. Adding a second site inside the
existing project gets a Chancel-named URL without migrating project data.
