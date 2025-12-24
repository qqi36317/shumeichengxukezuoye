import json
from openai import OpenAI

MOCK_JSON = """
{
  "title": "演示PPT",
  "slides": [
    {"type": "title", "heading": "欢迎", "content": "这是一个演示", "image_keywords": ["welcome"]},
    {"type": "content", "heading": "无 Key 模式", "content": "请输入 API Key 以启用智能生成。", "image_keywords": ["key"]}
  ]
}
"""

def parse_text_to_structure(text, api_key=None, base_url=None, model_name="gpt-3.5-turbo"):
    if not api_key: return json.loads(MOCK_JSON)
    
    try:
        client = OpenAI(api_key=api_key, base_url=base_url) if base_url else OpenAI(api_key=api_key)
        prompt = f"你是一个PPT生成助手。请将以下内容转换为JSON格式，包含title和slides(每页含heading, content, image_keywords)。不要返回Markdown标记。\n\n内容：{text[:3000]}"
        
        response = client.chat.completions.create(
            model=model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        content = response.choices[0].message.content.replace("```json", "").replace("```", "").strip()
        return json.loads(content)
    except Exception as e:
        print(f"Error: {e}")
        return json.loads(MOCK_JSON)