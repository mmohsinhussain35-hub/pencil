# -*- coding: utf-8 -*-
"""Finds the external tools the build needs on any Windows / macOS / Linux laptop.
Override any of them with an environment variable: PENCL_BROWSER, PENCL_FFMPEG, PENCL_NODE.
Run `python tools.py` to check what was found."""
import os, sys, shutil
from pathlib import Path

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent

_BROWSERS = {
    "win32": [r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe",
              r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe",
              r"%LocalAppData%\Microsoft\Edge\Application\msedge.exe",
              r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
              r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
              r"%LocalAppData%\Google\Chrome\Application\chrome.exe"],
    "darwin": ["/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
               "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
               "~/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"],
    "linux": [],
}
_BROWSER_CMDS = ["msedge", "microsoft-edge", "microsoft-edge-stable", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser"]


def _first(paths):
    for p in paths:
        p = Path(os.path.expanduser(os.path.expandvars(p)))
        if p.is_file():
            return str(p)
    return None


def browser():
    """Microsoft Edge or Google Chrome (both render identically for this project)."""
    env = os.environ.get("PENCL_BROWSER")
    if env and Path(env).is_file():
        return env
    plat = "win32" if sys.platform.startswith("win") else ("darwin" if sys.platform == "darwin" else "linux")
    found = _first(_BROWSERS[plat]) or next((shutil.which(c) for c in _BROWSER_CMDS if shutil.which(c)), None)
    if not found:
        sys.exit("No Edge or Chrome found. Install one, or set PENCL_BROWSER to its full path.")
    return found


def ffmpeg():
    exe = os.environ.get("PENCL_FFMPEG") or shutil.which("ffmpeg")
    if not exe:
        sys.exit("ffmpeg not found. Run the setup script, or set PENCL_FFMPEG to its full path.")
    return exe


def node():
    exe = os.environ.get("PENCL_NODE") or shutil.which("node")
    if not exe:
        sys.exit("Node.js not found. Install it from nodejs.org, or set PENCL_NODE.")
    return exe


def puppeteer_dir():
    d = BUILD / "node_modules" / "puppeteer-core"
    if not d.is_dir():
        sys.exit("puppeteer-core missing. Run:  cd _build ; npm install")
    return str(d)


if __name__ == "__main__":
    ok = True
    for name, fn in [("Browser", browser), ("ffmpeg", ffmpeg), ("Node.js", node), ("puppeteer-core", puppeteer_dir)]:
        try:
            print(f"OK    {name:15} {fn()}")
        except SystemExit as e:
            ok = False; print(f"MISS  {name:15} {e}")
    for mod in ("openpyxl", "numpy"):
        try:
            __import__(mod); print(f"OK    {mod:15} python package")
        except ImportError:
            ok = False; print(f"MISS  {mod:15} run: python -m pip install -r _build/requirements.txt")
    print("\nAll set." if ok else "\nSomething is missing (see above).")
