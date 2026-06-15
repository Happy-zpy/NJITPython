import re, json
with open('Python刷题.html', 'r', encoding='utf-8') as f:
    html = f.read()

result = {}
for paper in [4, 5]:
    questions = []
    for line in html.split('\n'):
        if f'paper:{paper}' in line:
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
    result[f'paper{paper}'] = questions

with open('paper45_images.json', 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

for paper in [4, 5]:
    key = f'paper{paper}'
    print(f'试卷{paper}: {len(result[key])}道题')
    for q in result[key][:5]:
        print(f"  ID {q['id']} | {q['type']} 第{q['number']}题 | {q['image']}")
    print('  ...')
