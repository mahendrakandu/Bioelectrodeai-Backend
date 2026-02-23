import os
import glob

replacements = {
    '"#F5F5F5"': '"@color/app_background"',
    '"#1A1A1A"': '"@color/text_header"',
    '"#333333"': '"@color/text_primary"',
    '"#888888"': '"@color/text_secondary"'
}

count = 0
files = glob.glob('app/src/main/res/layout/*.xml')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = content
    for old, new in replacements.items():
        new_content = new_content.replace(old, new)
        
    if content != new_content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        count += 1
            
print(f"Updated {count} layout files.")
