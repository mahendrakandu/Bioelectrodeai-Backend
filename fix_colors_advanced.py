import os
import glob
import re

files = glob.glob('app/src/main/res/layout/*.xml')

count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    new_content = content
    
    # Backgrounds mapping to app_background
    new_content = re.sub(
        r'android:background=\"#(FAFAFA|F5F7FA|F0F2F5|fafafa|f5f7fa|f0f2f5)\"', 
        r'android:background="@color/app_background"', 
        new_content
    )
    
    # Backgrounds mapping to card_background (often #FFFFFF or @android:color/white)
    new_content = re.sub(
        r'android:background=\"(@android:color/white|#FFFFFF|#ffffff)\"', 
        r'android:background="@color/card_background"', 
        new_content
    )
    
    # Card Backgrounds mapping to card_background
    new_content = re.sub(
        r'app:cardBackgroundColor=\"(@android:color/white|#FFFFFF|#ffffff|#FAFAFA|#fafafa)\"', 
        r'app:cardBackgroundColor="@color/card_background"', 
        new_content
    )
    
    # Text Primary
    new_content = re.sub(
        r'android:textColor=\"#(000000|212121|424242|333333)\"', 
        r'android:textColor="@color/text_primary"', 
        new_content,
        flags=re.IGNORECASE
    )
    
    # Text Secondary
    new_content = re.sub(
        r'android:textColor=\"#(757575|666666|888888|999999)\"', 
        r'android:textColor="@color/text_secondary"', 
        new_content,
        flags=re.IGNORECASE
    )
    
    if content != new_content:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(new_content)
        count += 1

print(f"Updated {count} layout files.")
