import json, re

with open('Python刷题.html', 'r', encoding='utf-8') as f:
    html = f.read()

questions = []
for line in html.split('\n'):
    if 'paper:' in line and 'id:' in line:
        id_match = re.search(r'id:(\d+)', line)
        paper_match = re.search(r'paper:(\d+)', line)
        img_match = re.search(r"image:'([^']+)'", line)
        if id_match and paper_match and img_match:
            questions.append((int(id_match.group(1)), int(paper_match.group(1)), img_match.group(1)))

with open('answers_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

papers = {}
for qid, paper, img in questions:
    if paper not in papers:
        papers[paper] = {'ids': [], 'missing': []}
    papers[paper]['ids'].append(qid)
    if str(qid) not in data:
        papers[paper]['missing'].append(qid)

print('各试卷答案完整性检查:')
print('=' * 50)
for paper in sorted(papers.keys()):
    info = papers[paper]
    total = len(info['ids'])
    missing_count = len(info['missing'])
    print(f'\n试卷 {paper}:')
    print(f'  题目总数: {total}')
    print(f'  ID范围: {min(info["ids"])} ~ {max(info["ids"])}')
    print(f'  缺失答案: {missing_count} 道')
    if info['missing']:
        print(f'  缺失ID: {info["missing"]}')
    else:
        print(f'  状态: 答案完整')
