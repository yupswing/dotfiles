#!/usr/bin/env python3
"""Collega/scollega le gem dvb locali via .bundle/config (BUNDLE_LOCAL__*).

  bundler_linker.py link   [nome...]   scommenta/aggiunge la riga (tutte le gem usate se nessun nome)
  bundler_linker.py unlink [nome...]   commenta la riga (resta nel file)
  bundler_linker.py list               stato delle gem usate dal Gemfile

I nomi si possono dare corti: "common" = "dvb_common".
Va lanciato dalla root del progetto rails.
"""
import re
import sys
from pathlib import Path

# Censimento: gem -> cartella locale
GEMS = {
    "dvb_common": "/home/simo/dev/dvb/rails-common",
    "dvb_auth": "/home/simo/dev/dvb/rails-auth",
    "dvb_serialization": "/home/simo/dev/dvb/rails-serialization",
    "dvb_profiler": "/home/simo/dev/dvb/rails-profiler",
    "dvb_nexi": "/home/simo/dev/dvb/rails-nexi",
    "dvb_pdf": "/home/simo/dev/dvb/rails-pdf",
    "dvb_providers": "/home/simo/dev/dvb/rails-providers",
    "dvb_spreadsheet": "/home/simo/dev/dvb/rails-spreadsheet",
    "dvb_opendata": "/home/simo/dev/dvb/rails-opendata",
    "dvb_test": "/home/simo/dev/dvb/rails-test",
}

GEMFILE = Path("Gemfile")
CONFIG = Path(".bundle/config")


def die(msg):
    sys.exit(f"ERRORE: {msg}")


def key(gem):
    return "BUNDLE_LOCAL__" + gem.upper()


def resolve(names):
    """Nomi da riga di comando -> nomi gem; errore se fuori dal censimento."""
    gems = []
    for name in names:
        gem = name if name in GEMS else f"dvb_{name}"
        if gem not in GEMS:
            die(f"'{name}' non è nel censimento. Gem note: {', '.join(GEMS)}")
        gems.append(gem)
    return gems


def used_gems():
    text = GEMFILE.read_text()
    return [g for g in GEMS if re.search(rf"^\s*gem\s+['\"]{g}['\"]", text, re.M)]


def find_line(lines, gem):
    """Indice della riga della gem (commentata o no) e se è attiva."""
    pattern = re.compile(rf"^\s*(#\s*)?{key(gem)}:")
    for i, line in enumerate(lines):
        m = pattern.match(line)
        if m:
            return i, m.group(1) is None
    return None, False


def link(names, lines):
    used = used_gems()
    explicit = resolve(names)
    for gem in explicit:
        if gem not in used:
            die(f"{gem} non è nel Gemfile di questo progetto")
    targets = explicit or used
    for gem in targets:
        if not Path(GEMS[gem]).is_dir():
            die(f"{gem}: la cartella {GEMS[gem]} non esiste")

    for gem in targets:
        new = f'{key(gem)}: "{GEMS[gem]}"'
        i, active = find_line(lines, gem)
        if active:
            print(f"  = {gem:20} già linkato")
        elif i is not None:
            lines[i] = new
            print(f"  + {gem:20} linkato -> {GEMS[gem]}")
        else:
            lines.append(new)
            print(f"  + {gem:20} linkato -> {GEMS[gem]} (riga aggiunta)")


def unlink(names, lines):
    targets = resolve(names) or list(GEMS)
    for gem in targets:
        i, active = find_line(lines, gem)
        if active:
            lines[i] = "# " + lines[i].lstrip()
            print(f"  - {gem:20} scollegato (riga commentata)")
        elif names:
            print(f"  = {gem:20} già scollegato")


def show(lines):
    for gem in used_gems():
        _, active = find_line(lines, gem)
        if active:
            print(f"  LOCALE {gem:20} -> {GEMS[gem]}")
        else:
            print(f"  git    {gem}")


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("link", "unlink", "list"):
        sys.exit(__doc__)
    if not GEMFILE.is_file():
        die(f"nessun Gemfile in {Path.cwd()}: lancialo dalla root del progetto rails")
    if not CONFIG.is_file():
        die(f"manca {CONFIG} in {Path.cwd()}")

    cmd, names = sys.argv[1], sys.argv[2:]
    lines = CONFIG.read_text().splitlines()
    before = list(lines)

    if cmd == "list":
        show(lines)
        return
    (link if cmd == "link" else unlink)(names, lines)

    if lines != before:
        CONFIG.write_text("\n".join(lines) + "\n")
        print("Fatto. Ricorda: bundle install")
    else:
        print("Nessuna modifica.")


if __name__ == "__main__":
    main()
