# Automatic local ZIP download (Windows)

1. In GitHub Desktop, fetch and pull the main branch.
2. Open Repository > Show in Explorer.
3. Double-click `Instaluj-ZIP.bat`. No administrator rights needed.

This installs local post-merge and post-rewrite Git hooks and downloads the ZIP for origin/main. Each successful merge/pull on main with new commits downloads the matching release, waiting briefly for GitHub Actions if necessary. The ZIP is stored in `.modpack-downloads/Alaskan-Wilderness-Reimagined.zip` and excluded locally from Git. The previous ZIP is kept if the new download fails. The script does not install the ZIP, change game files or upload it.

If no new changes were pulled, or a release failed, run the BAT again to retry. Use a recent GitHub Desktop version with Git hooks support. Existing unrelated hooks or custom hooks paths are not overwritten. To uninstall, delete the installed post-merge and post-rewrite hooks containing the alaskan-modpack-zip-sync marker and .git/modpack-zip-sync.ps1. The installer must be run separately on each computer.
