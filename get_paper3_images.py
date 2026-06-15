import re
with open('Python刷题.html', 'r', encoding='utf-8') as f:
    html = f.read()

questions = []
for line in html.split('\n'):
    if 'paper:3' in line:
        id_match = re.search(r'id:(\d+)', line)
        num_match = re.search(r'number:(\d+)', line)
        type_match = re.search(r"type:'([^']+)'", line)
        img_match = re.search(r"image:'([^']+)'", line)
        if id_match and img_match:
            questions.append({
                'id': int(id_match.group(1)),
                'number': int(num_match.group(1)) if num_match else 0,
                'type': type_match.group(1) if type_match else '',
                'image': img_match.group(1)
            })

for q in questions[:10]:
    print(f"ID {q['id']:3d} | {q['type']:10s} | 第{q['number']:2d}题 | {q['image']}")
