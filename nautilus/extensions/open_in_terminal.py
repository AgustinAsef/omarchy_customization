"""Nautilus extension: "Open in Terminal" for folders and the current view.

Uses xdg-terminal-exec, so it follows the default terminal set in
~/.config/xdg-terminals.list (Ghostty on Omarchy).
"""
import os
import shutil

from gi import require_version

require_version("Nautilus", "4.1")

from gi.repository import GObject, Gio, Nautilus


LABELS = {
    "es_AR": "Abrir en la terminal",
    "es": "Abrir en la terminal",
}
DEFAULT_LABEL = "Open in Terminal"


def _label():
    for var in ("LC_ALL", "LC_MESSAGES", "LANG"):
        value = os.environ.get(var)
        if value:
            locale = value.split(".")[0]
            return LABELS.get(locale) or LABELS.get(locale.split("_")[0], DEFAULT_LABEL)
    return DEFAULT_LABEL


class OpenInTerminalAction(GObject.GObject, Nautilus.MenuProvider):
    def _open(self, _menu, path):
        launcher = shutil.which("xdg-terminal-exec")
        if launcher and path:
            Gio.Subprocess.new([launcher, f"--dir={path}"], Gio.SubprocessFlags.NONE)

    def _item(self, name, path):
        item = Nautilus.MenuItem(name=name, label=_label())
        item.connect("activate", self._open, path)
        return [item]

    def get_file_items(self, files):
        if len(files) != 1 or not files[0].is_directory():
            return []
        location = files[0].get_location()
        return self._item("OpenInTerminal::Folder", location.get_path()) if location else []

    def get_background_items(self, folder):
        location = folder.get_location()
        return self._item("OpenInTerminal::Background", location.get_path()) if location else []
