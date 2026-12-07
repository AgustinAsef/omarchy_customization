# omarchy_customization

Personal customizations for [Omarchy](https://omarchy.org/).

## Nautilus: Open in Terminal

Adds an "Open in Terminal" entry ("Abrir en la terminal" on Spanish locales) to the
Nautilus right-click menu, on folders and on the folder background. It opens the
default terminal (`~/.config/xdg-terminals.list`, Ghostty on Omarchy) in that path.

## Install

Requires `nautilus-python` (bundled with Omarchy).

```bash
git clone git@github.com:AgustinAsef/omarchy_customization.git
cd omarchy_customization
./install.sh
```

`install.sh` symlinks the extension into `~/.local/share/nautilus-python/extensions/`
and quits Nautilus so it loads the extension on next start.
