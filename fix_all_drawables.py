import glob, re

files = glob.glob('app/src/main/res/drawable/*.xml')

count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = content
    
    # Solid colors
    new_content = re.sub(
        r'<solid\s+android:color=\"(@android:color/white|#FFFFFF|#ffffff|#FAFAFA|#F5F5F5|#F0F2F5)\"\s*/>', 
        r'<solid android:color="@color/card_background" />', 
        new_content,
        flags=re.IGNORECASE
    )
    
    new_content = re.sub(
        r'<solid\s+android:color=\"(#E0E0E0|#F8F9FA|#F9FAFB|#F5F6FA|#EDE7F6)\"\s*/>', 
        r'<solid android:color="@color/app_background" />', 
        new_content,
        flags=re.IGNORECASE
    )

    if content != new_content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        count += 1

print(f"Updated {count} drawable files.")
