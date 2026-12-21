# Linker per le librerie dvb locali. Da caricare nel .bashrc:
#   source ~/dev/happily-welfare-server/tmp/linkers/aliases.sh
#
#   yl list | link [nome...] | unlink [nome...]   pacchetti yarn  (@dvb/vue-*)
#   bl list | link [nome...] | unlink [nome...]   gem bundler     (dvb_*)
#
# Esempi: yl list, yl link common auth, bl unlink

LINKERS_DIR="~/.scripts"

alias yl="python3 $LINKERS_DIR/yarn_linker.py"
alias bl="python3 $LINKERS_DIR/bundler_linker.py"
