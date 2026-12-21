#!/usr/bin/env python3
"""Collega/scollega i pacchetti @dvb locali con yarn link (yarn v1).

  yarn_linker.py link   [nome...]   yarn link (tutti i pacchetti usati se nessun nome)
  yarn_linker.py unlink [nome...]   yarn unlink + yarn install --force
  yarn_linker.py list               stato dei pacchetti usati dal package.json

I nomi si possono dare corti: "common" = "@dvb/vue-common".
Va lanciato dalla root del progetto.
"""
import json
import subprocess
import sys
from pathlib import Path

# Censimento: pacchetto -> cartella locale
PKGS = {
    "@dvb/vue-common": "/home/simo/dev/dvb/vue-common",
    "@dvb/vue-auth": "/home/simo/dev/dvb/vue-auth",
    "@dvb/vue-bootstrap": "/home/simo/dev/dvb/vue-bootstrap",
    "@dvb/vue-serialization": "/home/simo/dev/dvb/vue-serialization",
    "@dvb/vue-nexi": "/home/simo/dev/dvb/vue-nexi",
}

PACKAGE_JSON = Path("package.json")
YARN_REGISTRY = Path.home() / ".config/yarn/link"  # dove `yarn link` registra i pacchetti


def die(msg):
    sys.exit(f"ERRORE: {msg}")


def resolve(names):
    """Nomi da riga di comando -> nomi pacchetto; errore se fuori dal censimento."""
    pkgs = []
    for name in names:
        pkg = name if name in PKGS else f"@dvb/vue-{name}"
        if pkg not in PKGS:
            die(f"'{name}' non è nel censimento. Pacchetti noti: {', '.join(PKGS)}")
        pkgs.append(pkg)
    return pkgs


def used_pkgs():
    """Pacchetti del censimento presenti nel package.json -> versione richiesta."""
    data = json.loads(PACKAGE_JSON.read_text())
    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    return {p: deps[p] for p in PKGS if p in deps}


def is_linked(pkg):
    return Path("node_modules", pkg).is_symlink()


def yarn(*args):
    return subprocess.run(["yarn", *args]).returncode == 0


def targets(names, used):
    explicit = resolve(names)
    for pkg in explicit:
        if pkg not in used:
            die(f"{pkg} non è nel package.json di questo progetto")
    return explicit or list(used)


def link(names):
    pkgs = targets(names, used_pkgs())
    for pkg in pkgs:
        if not (YARN_REGISTRY / pkg).exists():
            die(f"{pkg} non è registrato in yarn. Prima: cd {PKGS[pkg]} && yarn link")

    for pkg in pkgs:
        if is_linked(pkg):
            print(f"  = {pkg:24} già linkato")
        elif yarn("link", pkg):
            print(f"  + {pkg:24} linkato -> {PKGS[pkg]}")
        else:
            die(f"yarn link {pkg} fallito (quelli sopra restano linkati, eventualmente: yunlink)")


def unlink(names):
    pkgs = [p for p in targets(names, used_pkgs()) if is_linked(p)]
    if not pkgs:
        print("Niente da scollegare.")
        return
    for pkg in pkgs:
        if not yarn("unlink", pkg):
            die(f"yarn unlink {pkg} fallito")
        print(f"  - {pkg:24} scollegato")
    print("Ripristino i pacchetti da remoto (yarn install --force)...")
    if not yarn("install", "--force"):
        die("yarn install --force fallito")


def show():
    for pkg, version in used_pkgs().items():
        if is_linked(pkg):
            print(f"  LOCALE {pkg:24} -> {Path('node_modules', pkg).readlink()}")
        else:
            print(f"  remoto {pkg:24} {version.split('#')[-1]}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("link", "unlink", "list"):
        sys.exit(__doc__)
    if not PACKAGE_JSON.is_file():
        die(f"nessun package.json in {Path.cwd()}: lancialo dalla root del progetto")

    cmd, names = sys.argv[1], sys.argv[2:]
    if cmd == "list":
        show()
    elif cmd == "link":
        link(names)
    else:
        unlink(names)


if __name__ == "__main__":
    main()
