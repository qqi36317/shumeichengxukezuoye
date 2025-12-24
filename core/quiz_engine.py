import json
from openai import OpenAI

# 模拟的题目数据（如果没填 Key 就用这个）
MOCK_QUIZ = {
    "topic": "演示测验",
    "questions": [
        {
            "id": 1,
            "type": "单选",
            "question": "1+1等于几？",
            "options": ["1", "2", "3", "4"],
            "answer": "2",
            "analysis": "这是基础数学题。"
        },
        {
            "id": 2,
            "type": "单选",
            "question": "中国的首都是哪里？",
            "options": ["上海", "广州", "北京", "深圳"],
            "answer": "北京",
            "analysis": "北京是中国的政治文化中心。"
        }
    ]
}

def generate_quiz_data(topic: str, num: int = 3, api_key: str = None, base_url: str = None, model_name: str = "gpt-3.5-turbo"):
    """
    生成测验题目的核心函数
    """
    if not api_key:
        return MOCK_QUIZ

    if base_url:
        client = OpenAI(api_key=api_key, base_url=base_url)
    else:
        client = OpenAI(api_key=api_key)

    # 提示词：让 AI 扮演出题老师
    prompt = f"""
    请根据主题"{topic}"生成 {num} 道单选题。
    要求返回纯 JSON 格式，不要包含 Markdown 标记。
    JSON 结构必须如下：
    {{
        "topic": "{topic}",
        "questions": [
            {{
                "id": 1,
                "type": "单选",
                "question": "题目内容",
                "options": ["选项A", "选项B", "选项C", "选项D"],
                "answer": "正确选项的内容(必须完全匹配选项中的文字)",
                "analysis": "解析"
            }}
        ]
    }}
    """

    try:
        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {"role": "system", "content": "你是一个专业的出题老师，只输出 JSON。"},
                {"role": "user", "content": prompt}
            ]
        )
        content = response.choices[0].message.content
        # 清理可能存在的多余符号
        content = content.replace("```json", "").replace("```", "").strip()
        return json.loads(content)
    except Exception as e:
        print(f"出题失败: {e}")
        return {
            "topic": "出题出错",
            "questions": [
                {
                    "id": 1, 
                    "type": "单选", 
                    "question": f"发生错误: {str(e)}", 
                    "options": ["重试"], 
                    "answer": "重试", 
                    "analysis": "请检查 Key 或网络。"
                }
            ]
        }