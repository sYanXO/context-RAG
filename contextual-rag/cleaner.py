import re

def is_clean(line):
    # 1. ALWAYS keep lines with technical physics keywords
    keywords = ["plasma", "ideal", "debye", "ion", "electron", "state", "matter", "collision"]
    if any(k in line.lower() for k in keywords):
        return True
    
    # 2. Reject the "meta" junk (sidebar links and wiki code)
    junk = ["vte", "{\\displaystyle", "edit", "portal", "icon", "main article"]
    if any(j in line.lower() for j in junk):
        return False
        
    # 3. Only reject short lines if they DON'T have a keyword
    if len(line.split()) < 4:
        return False
        
    return True

with open("plasma.txt", "r") as f:
    lines = f.readlines()

clean_lines = [line.strip() for line in lines if is_clean(line)]

with open("plasma_clean.txt", "w") as f:
    f.write("\n".join(clean_lines))

print(f"Cleaned! Kept {len(clean_lines)} lines.")