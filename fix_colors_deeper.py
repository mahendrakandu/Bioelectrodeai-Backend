import glob, re

files = glob.glob('app/src/main/res/layout/*.xml')

count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = content
    
    # Backgrounds mapping to app_background
    new_content = re.sub(
        r'android:background=\"#(FAFAFA|F5F7FA|F0F2F5|F8F9FA|F9FAFB|F5F6FA|EDE7F6|E0E0E0)\"', 
        r'android:background="@color/app_background"', 
        new_content,
        flags=re.IGNORECASE
    )
    
    # Card Backgrounds mapping to card_background
    new_content = re.sub(
        r'app:cardBackgroundColor=\"(@android:color/white|#FFFFFF|#FAFAFA|#F0F4FC|#F4F8FE|#F2FBF8)\"', 
        r'app:cardBackgroundColor="@color/card_background"', 
        new_content,
        flags=re.IGNORECASE
    )
    
    # Headers
    new_content = re.sub(
        r'android:textColor=\"#(1A237E)\"', 
        r'android:textColor="@color/text_header"', 
        new_content,
        flags=re.IGNORECASE
    )

    # Text Primary
    new_content = re.sub(
        r'android:textColor=\"#(000000|212121|424242|333333|1A1A2E|1A1A1A)\"', 
        r'android:textColor="@color/text_primary"', 
        new_content,
        flags=re.IGNORECASE
    )
    
    # Text Secondary
    new_content = re.sub(
        r'android:textColor=\"#(757575|666666|888888|999999|555555|4A4A4A|777777|5D4037)\"', 
        r'android:textColor="@color/text_secondary"', 
        new_content,
        flags=re.IGNORECASE
    )
    
    if content != new_content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        count += 1

print(f"Updated {count} layout files.")
