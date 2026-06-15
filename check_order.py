import json, re

# 读取HTML中的questionBank
with open('Python刷题.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 提取试卷二的题目
questions = []
for line in html.split('\n'):
    if 'paper:2' in line:
        id_match = re.search(r'id:(\d+)', line)
        img_match = re.search(r"image:'([^']+)'", line)
        if id_match and img_match:
            questions.append((int(id_match.group(1)), img_match.group(1)))

# 读取JSON
with open('answers_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

errors = []
for qid, img in questions:
    key = str(qid)
    if key not in data:
        errors.append(f'ID {qid}: 答案缺失')

expected_ids = list(range(60, 119))
actual_ids = [q[0] for q in questions]
if actual_ids != expected_ids:
    errors.append(f'HTML题目ID不连续')

json_ids_60_118 = sorted([int(k) for k in data.keys() if 60 <= int(k) <= 118])
if json_ids_60_118 != expected_ids:
    errors.append(f'JSON中ID 60-118不连续')

if errors:
    print('发现错误:')
    for e in errors:
        print(f'  - {e}')
else:
    print('验证通过！')
    print(f'- HTML中试卷二题目数量: {len(questions)}')
    print(f'- JSON中ID 60-118答案数量: {len(json_ids_60_118)}')
    print(f'- ID范围: {json_ids_60_118[0]} ~ {json_ids_60_118[-1]}')
    print('- 所有ID连续且无缺失')
    print()
    print('图片文件名对应关系（前5条示例）:')
    for qid, img in questions[:5]:
        print(f'  ID {qid} -> {img}')
