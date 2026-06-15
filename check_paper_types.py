import re
with open('Python刷题.html', 'r', encoding='utf-8') as f:
    html = f.read()

for paper in [1,3,4,5]:
    types = {}
    for line in html.split('\n'):
        if f'paper:{paper}' in line:
            t = re.search(r"type:'([^']+)'", line)
            if t:
                t = t.group(1)
                types[t] = types.get(t, 0) + 1
    print(f'试卷{paper}: {types}')
