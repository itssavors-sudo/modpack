# Player setup (one time, about 10 minutes)

Once this is set up, your mods update themselves every time you press Play. You never need to download mod files again.

You need **Prism Launcher**, which is free. The CurseForge app can't do automatic syncing.

## 1. Install Prism Launcher

Download it from https://prismlauncher.org and sign in with your Microsoft or Minecraft account.

## 2. Set up Java 17

Minecraft 1.20.1 needs Java 17, and the auto-updater needs Prism to know where it is. **Do this step even if Prism says it downloads Java automatically.** Automatic download happens too late for the updater.

1. Click **Settings** in Prism's top toolbar, then go to **Java**.
2. Click **Download** next to the Java path. In some versions it's under **Java Management → Download Java**.
3. Choose **Java 17**, either "Mojang Java (17)" or "Eclipse Temurin 17", and wait for it to finish.
4. Make sure that Java 17 is now selected as the **Java path**. Click **Auto-detect** if it isn't, pick the 17 entry, then close Settings.
5. After you create the instance (step 3), check it too: right-click it → **Edit** → **Settings** → **Java**. If **Java installation** is ticked there, it must also point to Java 17 (click **Auto-detect** and pick the 17 entry). A ticked box with an empty path causes the "Access is denied" error.

## 3. Create the instance

1. Click **Add Instance**.
2. Click **Custom** in the left sidebar (not a modpack source), then pick **1.20.1** in the version list.
3. At the bottom, under **Mod loader**, choose **Forge** → **47.4.28**. If it isn't listed, untick the filter to show all versions.
4. Name it (for example "Voltz Tekkit") and click **OK**.

## 4. Add the auto-updater

1. Download `packwiz-installer-bootstrap.jar`. The pack owner can send it to you, or get it from https://github.com/packwiz/packwiz-installer-bootstrap/releases
2. Right-click the new instance → **Folder**. Open the **`minecraft`** folder (it may be called `.minecraft`) and put `packwiz-installer-bootstrap.jar` inside it.
3. Right-click the instance → **Edit** → **Settings** → **Custom commands**. Tick **Custom commands**, and in **Pre-launch command** paste the line below, (this is the pack's link):
   ```
   "$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/itssavors-sudo/modpack/main/pack.toml
   ```
4. While you're in **Settings**, open **Java** and set **Maximum memory** to **8192 MB** (8 GB). This pack is big.

## 5. Play

Click **Launch**. The first time, a small window downloads all 134 mods, which takes a few minutes. Every launch after that only takes a second or two, unless the pack changed.

If a window lists a mod you need to **download manually**: click its link, download that file, and put it where the window says. Then launch again.

## Problems

- **"Process failed to start: Access is denied"** in the log: Prism has no Java 17 set. Do step 2, then launch again.

- **"Mismatched mod list" when joining the server:** close the game and launch again so it updates.
- **Crash on startup:** send the pack owner the newest file from the instance's `minecraft/crash-reports` folder.
- **Don't add or remove mods yourself** in this instance. The updater manages the mods folder.
