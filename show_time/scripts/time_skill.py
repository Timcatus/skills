# 最简单的 skill：获取当前时间
from datetime import datetime

def get_current_time():
    """返回当前的日期和时间（格式：年-月-日 时:分:秒）"""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# 模拟 AI 调用这个 skill
if __name__ == "__main__":
    print(get_current_time())