# How to join (about 5 minutes)

Your mods update themselves every time you press Play. You never download mod files yourself.

## 1. Install Prism Launcher

Download it from https://prismlauncher.org, install it, and sign in with your Microsoft/Minecraft account when it asks.

## 2. Import the pack

1. Click **Add Instance**, then **Import** in the left sidebar.
2. Paste this link into the box and click **OK**:
   ```
   https://raw.githubusercontent.com/itssavors-sudo/modpack/main/Critical-Mass-Prism.zip
   ```

A **Critical Mass** instance appears. Forge, 8 GB of memory and the auto-updater are already set up in it.

## 3. Play

Select **Critical Mass** and click **Launch**.

The first launch takes a few minutes: Prism downloads Java 17, then a small window downloads all 134 mods. After that, launches are quick and only download what changed.

---

## If something goes wrong

- **A window lists mods to "download manually":** click each link, download the file, and put it where the window says. Then launch again.
- **"Process failed to start: Access is denied"** in the log: Prism couldn't set up Java by itself. Right-click the instance → **Edit** → **Settings** → **Java**. Tick **Java installation**, click **Download** → **Java 17**, select it, and launch again.
- **The game starts but has no mods** (no "Mods" button on the title screen): right-click the instance → **Edit** → **Version**. Select **Forge**, click **Enable**, and launch again.
- **"Mismatched mod list" when joining the server:** close the game and launch again so it updates.
- **Crash on startup:** send the pack owner the newest file from the instance's `minecraft/crash-reports` folder (right-click the instance → **Folder**).
- **Don't add or remove mods yourself** in this instance. The updater manages the mods folder.
