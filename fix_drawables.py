import os
import glob
import re

count = 0
files = glob.glob('app/src/main/res/drawable/*.xml')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = re.sub(r'<solid\s+android:color="#FFFFFF"\s*/>', r'<solid android:color="@color/card_background" />', content)
    
    if content != new_content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        count += 1
            
print(f"Updated {count} drawable files.")
