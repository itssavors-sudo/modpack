# Server setup

The server syncs from the same pack link as players, but with `-s server`, so it skips the 3 client-only mods (Embeddium, Mouse Tweaks, Fusion) automatically.

The server needs **Forge 1.20.1-47.4.28** and **Java 17**.

## The sync command

Run this in the server's main folder, the one with `mods/` and `server.properties`, **before** starting the server:

```
java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/itssavors-sudo/modpack/main/pack.toml
```

- `-g` runs without a window (servers have no screen).
- `-s server` installs server-side mods only.
- `packwiz-installer-bootstrap.jar` must be in that folder.

## On your own PC (Windows)

Put `packwiz-installer-bootstrap.jar` in the server folder and make a `start.bat` there:

```bat
@echo off
java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/itssavors-sudo/modpack/main/pack.toml
call run.bat
```

Start the server with `start.bat` from now on. It updates mods, then starts Forge.

## On a hosting company

**If the panel lets you change the startup command** (many do, under "Startup" or "Startup parameters"): put the sync command in front of the normal start, joined with `&&`. For example:

```
java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/itssavors-sudo/modpack/main/pack.toml && java @user_jvm_args.txt @libraries/net/minecraftforge/forge/1.20.1-47.4.28/unix_args.txt nogui
```

Upload `packwiz-installer-bootstrap.jar` to the server's main folder first. If you're unsure, the host's support can set up a "pre-start command" for you.

**If it doesn't:** run the sync command on your own PC in an empty folder, then upload the resulting `mods` folder with the panel's file manager or SFTP, replacing the old one.

## Notes

- If a CurseForge mod needs a manual download, the `-g` sync stops and names the file. Download it on your PC, upload it to `mods/`, and run the sync again.
- Restart the server after you push a pack change. It only syncs at startup.
- Back up the world before removing mods.
