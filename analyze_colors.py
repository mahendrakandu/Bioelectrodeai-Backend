import glob, re
from collections import Counter

bg_colors = Counter()
text_colors = Counter()
card_bg_colors = Counter()

files = glob.glob('app/src/main/res/layout/*.xml')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    for match in re.findall(r'android:background="([^"]+)"', content):
        if not match.startswith('@color/app_background') and not match.startswith('@color/card_background') and 'gradient' not in match and '?attr' not in match and '@drawable' not in match and '@android:color/transparent' not in match and 'bg_border' not in match:
            bg_colors[match] += 1
            
    for match in re.findall(r'app:cardBackgroundColor="([^"]+)"', content):
        if 'card_background' not in match:
            card_bg_colors[match] += 1
            
    for match in re.findall(r'android:textColor="([^"]+)"', content):
        if 'text_' not in match and '@android:color/white' not in match and '#FFFFFF' not in match and '#ffffff' not in match:
            text_colors[match] += 1

print('Suspicious Backgrounds:', bg_colors.most_common(20))
print('Suspicious Card Backgrounds:', card_bg_colors.most_common(20))
print('Suspicious Texts:', text_colors.most_common(20))
