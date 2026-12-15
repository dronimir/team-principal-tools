"""Build the offline desktop installer using the Windows .NET Framework compiler."""

import os
from pathlib import Path
import subprocess
import tempfile


def windows_path(path):
    if os.name == "nt":
        return str(path.resolve())
    return subprocess.check_output(
        ["wslpath", "-w", str(path.resolve())], text=True
    ).strip()


def build_installer(out):
    windows = Path(os.environ["WINDIR"]) if os.name == "nt" else Path("/mnt/c/Windows")
    compiler = windows / "Microsoft.NET/Framework/v4.0.30319/csc.exe"
    common = [
        str(compiler),
        "/nologo",
        "/optimize+",
        "/debug-",
        "/warnaserror+",
        "/resource:" + windows_path(Path("CareerEditor.html")) + ",CareerEditor.html",
    ]
    source = windows_path(Path("CareerInstaller.cs"))
    with tempfile.TemporaryDirectory(dir=out) as folder:
        temp = Path(folder)
        test = temp / "test.exe"
        subprocess.run(
            [
                *common,
                "/main:TestInstaller",
                "/out:" + windows_path(test),
                source,
                windows_path(Path("TestInstaller.cs")),
            ],
            check=True,
        )
        if os.name != "nt":
            test.chmod(0o700)
        subprocess.run(
            [
                str(test.resolve()),
                windows_path(temp),
                windows_path(Path("CareerEditor.html")),
            ],
            check=True,
        )
        installer = temp / "Onimir-Career-Editor.exe"
        subprocess.run(
            [*common, "/target:winexe", "/out:" + windows_path(installer), source],
            check=True,
        )
        data = installer.read_bytes()
        assert data.count(Path("CareerEditor.html").read_bytes()) == 1
        installer.replace(out / installer.name)
