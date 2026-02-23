import os
import glob
import re

files = glob.glob('app/src/main/java/com/simats/learning/**/*.kt', recursive=True)

count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = content
    
    # Text Primary (#000000, #1A1A1A, #212121, #333333, #424242, #444444)
    new_content = re.sub(
        r'(android\.graphics\.)?Color\.parseColor\(\"#(000000|1A1A1A|212121|333333|424242|444444)\"\)', 
        r'androidx.core.content.ContextCompat.getColor(if (this is android.content.Context) this else (if (this is android.view.View) this.context else null)!!, com.simats.learning.R.color.text_primary)', 
        new_content,
        flags=re.IGNORECASE
    )
    
    # Text Secondary (#666666, #757575, #888888, #999999)
    new_content = re.sub(
        r'(android\.graphics\.)?Color\.parseColor\(\"#(666666|757575|888888|999999)\"\)', 
        r'androidx.core.content.ContextCompat.getColor(if (this is android.content.Context) this else (if (this is android.view.View) this.context else null)!!, com.simats.learning.R.color.text_secondary)', 
        new_content,
        flags=re.IGNORECASE
    )
    
    if content != new_content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        count += 1

print(f"Updated {count} Kotlin files.")
