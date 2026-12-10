# Task 0 spike (throwaway): PyInstaller one-folder build of hello.py under MSYS2 UCRT64.
a = Analysis(
    ['hello.py'],
    hooksconfig={"gi": {"module-versions": {"Gtk": "4.0"}, "icons": ["Adwaita"], "themes": ["Adwaita"],
                        "languages": ["en_US"]}},
)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name='hello', console=True)
coll = COLLECT(exe, a.binaries, a.datas, name='hello')
