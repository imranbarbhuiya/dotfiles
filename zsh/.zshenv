# Agent commands can run without either of the login or interactive startup files.
if [[ ! -o login && ! -o interactive && -n ${ZSH_EXECUTION_STRING-} && -r "$HOME/.shellenv" ]]; then
    source "$HOME/.shellenv" --command-only
fi
