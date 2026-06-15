import json

with open('answers_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 删除试卷二（ID 60-118）
removed_paper2 = 0
for i in range(60, 119):
    key = str(i)
    if key in data:
        del data[key]
        removed_paper2 += 1

# 删除试卷五最后一题（ID 295）
removed_295 = 0
if '295' in data:
    del data['295']
    removed_295 += 1

with open('answers_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'已删除试卷二答案: {removed_paper2} 条（ID 60-118）')
print(f'已删除试卷五最后一题: {removed_295} 条（ID 295）')
print(f'剩余答案总数: {len(data)} 条')

# 验证各试卷状态
papers = {
    '试卷1': list(range(1, 60)),
    '试卷3': list(range(119, 178)),
    '试卷4': list(range(178, 237)),
    '试卷5': list(range(237, 295)),
}

for name, ids in papers.items():
    has_all = all(str(i) in data for i in ids)
    print(f'{name}: {"完整" if has_all else "缺失"} ({len(ids)}题)')
