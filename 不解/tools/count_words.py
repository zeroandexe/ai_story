import sys
import os


def count_chars(text):
    """
    统计文本中的字符数，包含中英文、符号，忽略空白符。
    """
    # 移除所有空白字符（空格、制表符、换行符等）
    cleaned = ''.join(text.split())
    
    # 统计总字符数（去除空白后）
    total = len(cleaned)
    
    # 统计中文字符（Unicode范围：\u4e00-\u9fff）
    chinese = sum(1 for c in cleaned if '\u4e00' <= c <= '\u9fff')
    
    # 统计英文（a-z, A-Z）
    english = sum(1 for c in cleaned if c.isalpha() and not ('\u4e00' <= c <= '\u9fff'))
    
    # 统计数字
    digits = sum(1 for c in cleaned if c.isdigit())
    
    # 统计其他符号（非中文、非英文、非数字）
    symbols = total - chinese - english - digits
    
    return {
        'total': total,
        'chinese': chinese,
        'english': english,
        'digits': digits,
        'symbols': symbols,
        'whitespace_removed': len(text) - total,
        'original_length': len(text)
    }


def count_file(filepath):
    """
    读取文件并统计字符。
    """
    if not os.path.exists(filepath):
        print(f"错误：文件不存在 - {filepath}")
        return None
    
    if not os.path.isfile(filepath):
        print(f"错误：路径不是文件 - {filepath}")
        return None
    
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except UnicodeDecodeError:
        try:
            with open(filepath, 'r', encoding='gbk') as f:
                content = f.read()
            print(f"提示：文件使用 GBK 编码读取")
        except Exception as e:
            print(f"错误：无法读取文件 - {e}")
            return None
    except Exception as e:
        print(f"错误：读取文件时出错 - {e}")
        return None
    
    return count_chars(content)


def print_result(filepath, result):
    """打印统计结果。"""
    if result is None:
        return
    
    print("=" * 55)
    print(f"文件: {filepath}")
    print(f"原始长度: {result['original_length']} 字符")
    print("=" * 55)
    print(f"  总字符数（忽略空白）: {result['total']}")
    print(f"  ├─ 中文字符: {result['chinese']}")
    print(f"  ├─ 英文字符: {result['english']}")
    print(f"  ├─ 数字字符: {result['digits']}")
    print(f"  └─ 符号字符: {result['symbols']}")
    print(f"  被忽略的空白字符: {result['whitespace_removed']}")
    print("=" * 55)


# ============ 主程序 ============

if __name__ == '__main__':
    # 检查命令行参数
    if len(sys.argv) < 2:
        print("用法: python char_counter.py <文件路径>")
        print("示例: python char_counter.py ./myfile.txt")
        sys.exit(1)
    
    # 获取文件路径
    filepath = sys.argv[1]
    
    # 执行统计
    result = count_file(filepath)
    print_result(filepath, result)
