"""Task 0 spike (throwaway): does a frozen GTK 4 + libadwaita window open on Windows?
Writes spike-ok.txt (with the GTK/Adw versions) 2 s after the window is mapped, quits after 15 s."""
import os

import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, GLib, Gtk  # noqa: E402

OUT = os.environ.get("SPIKE_OUT", "spike-ok.txt")


def on_activate(app):
    win = Adw.ApplicationWindow(application=app, title="Inkpot spike")
    win.set_default_size(520, 220)
    win.set_content(Gtk.Label(label="Inkpot on Windows: GTK 4 + libadwaita"))

    def write_ok():
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(f"ok gtk {Gtk.get_major_version()}.{Gtk.get_minor_version()}.{Gtk.get_micro_version()} "
                    f"adw {Adw.get_major_version()}.{Adw.get_minor_version()}.{Adw.get_micro_version()}\n")
        return False

    def on_map(*_):
        GLib.timeout_add(2000, write_ok)
        GLib.timeout_add(15000, lambda: (app.quit(), False)[1])

    win.connect("map", on_map)
    win.present()


app = Adw.Application(application_id="io.pilnk.inkpot.spike")
app.connect("activate", on_activate)
app.run(None)
