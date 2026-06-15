import json
with open('answers_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print('试卷3 (ID 119-128) 部分答案内容:')
for i in range(119, 129):
    key = str(i)
    if key in data:
        ans = data[key]["answer"]
        exp = data[key]["explanation"][:60]
        print(f'ID {key}: {ans:10s} | {exp}...')
