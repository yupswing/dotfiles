# Linker per le librerie dvb locali. Da caricare nel .bashrc:
#   source ~/dev/happily-welfare-server/tmp/linkers/aliases.sh
#
#   yl list | link [nome...] | unlink [nome...]   pacchetti yarn  (@dvb/vue-*)
#   bl list | link [nome...] | unlink [nome...]   gem bundler     (dvb_*)
#
# Esempi: yl list, yl link common auth, bl unlink

LINKERS_DIR="~/.scripts"

alias yld="python3 $LINKERS_DIR/yarn_linker.py list"
alias yll="python3 $LINKERS_DIR/yarn_linker.py link"
alias ylu="python3 $LINKERS_DIR/yarn_linker.py unlink"

alias bld="python3 $LINKERS_DIR/bundler_linker.py list"
alias bll="python3 $LINKERS_DIR/bundler_linker.py link"
alias blu="python3 $LINKERS_DIR/bundler_linker.py unlink"
