import os
import re

dir_path = r'c:\Users\shaya\OneDrive\Desktop\Demo 1\demo-plumbing'

favicon_tags = '''
    <link rel="icon" href="./favicon.ico" type="image/x-icon">
    <link rel="icon" href="./favicon.png" type="image/png">
    <link rel="apple-touch-icon" href="./apple-touch-icon.png">
</head>'''

for filename in os.listdir(dir_path):
    if not filename.endswith('.html'): continue
    filepath = os.path.join(dir_path, filename)
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace favicon
    content = content.replace('</head>', favicon_tags)
    
    # Replace links
    content = content.replace('tel:9085550123', 'tel:6095550123')
    
    # Replace specific text nodes with regex to handle flexible whitespace
    content = re.sub(r'<i class="fa-solid fa-phone-volume"></i>\s*Call Now:\s*908-555-0123', ' 609-555-0123', content)
    content = re.sub(r'Call Now:\s*908-555-0123', ' 609-555-0123', content)
    content = re.sub(r'<i class="fa-solid fa-phone"></i>\s*908-555-0123', ' 609-555-0123', content)
    content = content.replace('>908-555-0123<', '> 609-555-0123<')
    content = content.replace('(908) 555-0123', '(609) 555-0123')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print('Replacement complete.')
