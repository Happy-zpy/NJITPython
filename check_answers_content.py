import json
with open('answers_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('试卷4 (ID 178-188) 部分答案内容:')
for i in range(178, 188):
    key = str(i)
    if key in data:
        ans = data[key]["answer"]
        exp = data[key]["explanation"][:60]
        print(f'ID {key}: {ans:10s} | {exp}...')

print()
print('试卷5 (ID 237-247) 部分答案内容:')
for i in range(237, 247):
    key = str(i)
    if key in data:
        ans = data[key]["answer"]
        exp = data[key]["explanation"][:60]
        print(f'ID {key}: {ans:10s} | {exp}...')
