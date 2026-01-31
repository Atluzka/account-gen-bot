import os
import time
from colorama import Fore

def Load():
    global Combos, fname
    target_file = 'combos.txt'
    
    if not os.path.exists(target_file):
        print(Fore.LIGHTRED_EX + f"File '{target_file}' not found.")
        return 

    fname = os.path.splitext(os.path.basename(target_file))[0]
    
    try:
        with open(target_file, 'r', encoding='utf-8') as e:
            raw_lines = e.readlines()
            
            cleaned_list = []
            for line in raw_lines:
                line = line.strip()
                if line:
                    # Splits at the first space and takes the email:pass part
                    combo = line.split(' ')[0]
                    cleaned_list.append(combo)
            
            # Remove duplicates using set
            Combos = list(set(cleaned_list))
            
            dupes_removed = len(raw_lines) - len(Combos)
            print(Fore.LIGHTBLUE_EX + f"[{dupes_removed}] Extras/Dupes Removed.")
            print(Fore.LIGHTBLUE_EX + f"[{len(Combos)}] Cleaned Combos Loaded.")
            
    except Exception as err:
        print(Fore.LIGHTRED_EX + f"Error processing file: {err}")
        time.sleep(2)