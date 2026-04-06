import re

with open('out.js', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

match = re.search(r'var _0x[0-9a-fA-F]+=\[(.*?)\];', content)
if not match:
    print("Array not found")
else:
    arr_content = match.group(1)
    items = re.findall(r'"(.*?)"', arr_content)
    
    with open('decoded_assets.txt', 'w', encoding='utf-8') as out_f:
        for item in items:
            decoded = re.sub(r'\\x([0-9a-fA-F]{2})', lambda m: chr(int(m.group(1), 16)), item)
            if 'img/' in decoded or 'sound/' in decoded or 'lang/' in decoded or '.png' in decoded or '.json' in decoded or '.mp3' in decoded:
                if len(decoded) > 3 and ' ' not in decoded:
                    out_f.write(decoded + '\n')
    print("Done")
