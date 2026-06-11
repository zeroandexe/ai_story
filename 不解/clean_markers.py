import re

with open('chapter-rehearsals/ch-005-script-working.md', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove (扮演...时请求修改：...原文：...) blocks
# The pattern spans multiple lines
pattern = r'\n\(扮演[^)]+时请求修改：\n原因：[^)]+\n原文：[^)]+\)\n'
content = re.sub(pattern, '\n', content, flags=re.DOTALL)

# Also handle cases where 原文 might span multiple lines or contain special chars
# Let's use a more robust approach: match from (扮演 to the closing )
# But we need to be careful not to match across unrelated boundaries

def remove_marker_blocks(text):
    result = []
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('(扮演') and '时请求修改：' in line:
            # Skip until we find a line that ends with ')'
            # But the closing ) might be on its own line or at end of a line
            skip = True
            # Check if this single line contains the whole block
            if line.rstrip().endswith(')'):
                i += 1
                continue
            j = i + 1
            while j < len(lines):
                if lines[j].rstrip().endswith(')'):
                    i = j + 1
                    break
                j += 1
            else:
                # No closing found, keep as is
                result.append(line)
                i += 1
        else:
            result.append(line)
            i += 1
    return '\n'.join(result)

content = remove_marker_blocks(content)

with open('chapter-rehearsals/ch-005-script-working.md', 'w', encoding='utf-8') as f:
    f.write(content)

print("Cleaned marker blocks")
