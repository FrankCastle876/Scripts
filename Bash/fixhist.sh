#!/usr/bin/bash

mv ~/.bash_history ~/.bash_history_bad 
strings ~/.bash_history_bad >  ~/.bash_history
history -r ~/.bash_history 
rm ~/.bash_history_bad

echo "Open a new session to take effect"
