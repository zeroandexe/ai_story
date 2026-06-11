import re
with open('chapters-story/ch-005.md', 'r', encoding='utf-8') as f:
    text = f.read()
chinese_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
english_words = len(re.findall(r'[a-zA-Z]+', text))
print('Chinese chars:', chinese_chars)
print('English words:', english_words)
print('Approx word count:', chinese_chars + english_words)
