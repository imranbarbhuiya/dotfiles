export ZSH="$HOME/.oh-my-zsh"

ZSH_THEME=""

DISABLE_AUTO_TITLE="true"

plugins=(
    git
    zsh-autosuggestions
)

source "$ZSH/oh-my-zsh.sh"

unset LESS

# PATH and exported variables are shared with bash.
source "$HOME/.shellenv"

[ -s "$BUN_INSTALL/_bun" ] && source "$BUN_INSTALL/_bun"

eval "$(starship init zsh)"
