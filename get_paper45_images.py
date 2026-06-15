import re
with open('Python刷题.html', 'r', encoding='utf-8') as f:
    html = f.read()

for paper in [4, 5]:
    print(f'\n试卷{paper}前5题:')
    count = 0
    for line in html.split('\n'):
        if f'paper:{paper}' in line:
            id_match = re.search(r'id:(\d+)', line)
            num_match = re.search(r'number:(\d+)', line)
            img_match = re.search(r"image:'([^']+)'", line)
            if id_match and img_match:
                print(f"ID {id_match.group(1)} | 第{num_match.group(1) if num_match else '?'}题 | {img_match.group(1)}")
                count += 1
                if count >= 5:
                    break
