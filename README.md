# Voltz x Tekkit x FTB x ATM: packwiz pack

**Minecraft 1.20.1 · Forge 47.4.28 · 134 mods** (131 on both sides, 3 client-only)

This folder is the whole modpack as a list: one small `.toml` file per mod that says where to download it, plus its checksum. You put this folder online once, on GitHub. After that, every player's game and the server sync to it automatically each time they start, adding new mods and removing ones you dropped.

- Players: see [PLAYERS.md](PLAYERS.md). They install Prism Launcher and import `Voltz-Tekkit-Prism.zip` from this repo by its link. It comes with Forge, memory and the auto-updater already set.
- Server: see [SERVER.md](SERVER.md).

## One-time setup: put it on GitHub

1. Make a free account at https://github.com and create a **public** repository, for example `modpack`. Leave it empty: no README, no license.
2. Upload this folder's contents. The easiest way is **GitHub Desktop** (https://desktop.github.com):
   - **File → Add local repository →** choose this `packwiz` folder. It will offer to "create a repository" here; accept.
   - **Publish repository**, untick "Keep this code private", and publish.
3. Your pack link is:
   ```
   https://raw.githubusercontent.com/itssavors-sudo/modpack/main/pack.toml
   ```
   Open it in a browser. If you see the text of `pack.toml`, it works. Send this link to your players and put it in the server's start command.

`.gitattributes` stops Git from changing line endings. Keep it, or the checksums stop matching.

## Changing mods later

1. Change the files in `mods/`:
   - **Remove a mod:** delete its `.pw.toml` file.
   - **Add or update a mod:** ask Claude. It writes the `.pw.toml` with the right link and checksum. Claude asks before adding any new mod.
2. Run `py refresh.py --bump`. It rebuilds `index.toml` and raises the pack version.
3. In GitHub Desktop: **Commit**, then **Push origin**.
4. Everyone gets the change the next time they start the game, and the server on its next restart.

**Back up the server world before removing mods.** Removing a mod deletes its blocks and items from the world.

## Things to know

- **`Voltz-Tekkit-Prism.zip`** is the ready-made Prism instance players import. It holds no mods, only settings and the updater, so you never need to rebuild it when mods change. Rebuild it only if the Forge or Minecraft version changes.

- **GeckoLib is pinned to 4.8.4** (`pin = true` in its file). 4.8.5 and later crash Superb Warfare. Don't update it until Superb Warfare is updated.
- **Client-only mods** (`side = "client"`): Embeddium, Mouse Tweaks and Fusion. The server skips them automatically.
- **107 mods download from Modrinth, 27 from CurseForge.** The CurseForge ones download through CurseForge's API. If a CurseForge author doesn't allow downloads outside their site, the installer shows a window with a link to download that file by hand. It's a one-time thing per version.
- Only `mods/` is synced for now. To also sync config files, copy them into a `config/` folder here and run `refresh.py`. It picks them up automatically.
- Don't update mods with the CurseForge app's **Update** button in your own game. Your copy would stop matching what everyone else gets. Update here instead, then everyone, you included, gets the same thing.
