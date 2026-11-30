from session import *
import sys

import os

def show_live_media_banner():
    if sys.stdout.isatty():
        os.system("cls" if os.name == "nt" else "clear")
    print("\033[1;32m" + r""" _     _             __  __          _ _        
| |   (_)_   _____  |  \/  | ___  __| (_) __ _ 
| |   | \\ \\ / / _ \\ | |\\/| |/ _ \\/ _` | |/ _` |
| |___| |\\ V /  __/ | |  | |  __/ (_| | | (_| |
|_____|_| \\_/ \\___| |_|  |_|\\___|\\__,_|_|\\__,_|""" + "\033[0m")
    print("\033[0;91m" + r""" _____       _            _        _                            _            
| ____|_ __ | |_ ___ _ __| |_ __ _(_)_ __  _ __ ___   ___ _ __ | |_ 
|  _| | '_ \\| __/ _ \\ '__| __/ _` | | '_ \\| '_ ` _ \\ / _ \\ '_ \\| __|
| |___| | | | ||  __/ |  | || (_| | | | | | | | | | |  __/ | | | |_ 
|_____|_| |_|\\__\\___|_|   \\__\\__,_|_|_| |_|_| |_| |_|\\___|_| |_|\\__|""" + "\033[0m")
    print("\033[0;90mDEVELOPMENT • AUTOMATION • OPEN SOURCE • AI INNOVATION • DIGITAL SOLUTIONS\033[0m\\n")

show_live_media_banner()

# Taked session file path as command line argument and passed to following method
sessionFilePath = sys.argv[1]

sessionGenerator(sessionFilePath)
