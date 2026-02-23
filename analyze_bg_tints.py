import glob, re
from collections import Counter

tint_colors = Counter()

files = glob.glob('app/src/main/res/layout/*.xml')
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    
    for match in re.findall(r'app:backgroundTint=\"([^\"]+)\"', content):
        if 'color' not in match:
            tint_colors[match] += 1
            
    for match in re.findall(r'android:backgroundTint=\"([^\"]+)\"', content):
        if 'color' not in match:
            tint_colors[match] += 1

print('Suspicious Background Tints:', tint_colors.most_common(20))
