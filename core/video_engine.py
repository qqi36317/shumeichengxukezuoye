import asyncio
import edge_tts
import os

# --- 关键修改：我们要一个个点名，告诉电脑我们要用哪些工具 ---
# 这样 VS Code 就不会报错说“未定义”了
from moviepy.editor import (
    AudioFileClip, 
    ColorClip, 
    TextClip, 
    CompositeVideoClip, 
    concatenate_videoclips
)

async def get_audio(text, voice, out_path):
    """生成语音文件"""
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(out_path)

def ppt_to_video_process(ppt_file, voice_style="zh-CN-XiaoxiaoNeural"):
    """
    将PPT转换为视频的核心流程
    """
    # 简化演示：我们用3个纯色画面来代表PPT的页面
    clips = []
    
    # 这里定义了3页PPT的内容：[文字, 背景颜色(红,绿,蓝)]
    texts = ["欢迎学习本课程", "这是第一章核心内容", "感谢观看"]
    colors = [(50, 50, 150), (50, 150, 50), (150, 50, 50)]
    
    # 确保输出目录存在
    os.makedirs("output", exist_ok=True)
    
    # 循环处理每一页
    for i in range(3):
        # 1. 生成语音
        audio_path = f"output/audio_{i}.mp3"
        # 这是一个异步操作，我们要用 asyncio.run 来运行它
        asyncio.run(get_audio(texts[i], voice_style, audio_path))
        
        # 2. 读取刚才生成的语音，获取它的时长
        audio = AudioFileClip(audio_path)
        
        # 3. 制作画面（用纯色块代替PPT图片），时长设为语音时长+0.5秒
        img = ColorClip(size=(1280, 720), color=colors[i], duration=audio.duration + 0.5)
        
        # 4. 制作字幕
        # 注意：如果您的电脑没有安装 ImageMagick，这一步可能会报错。
        # 如果报错，请把下面这几行关于 txt 的代码注释掉（前面加#）
        try:
            txt = TextClip(texts[i], fontsize=50, color='white', font='Arial')
            txt = txt.set_pos('center').set_duration(audio.duration + 0.5)
            # 把画面和字幕叠在一起
            video_part = CompositeVideoClip([img, txt])
        except Exception as e:
            print(f"字幕生成失败，跳过字幕: {e}")
            video_part = img  # 如果字幕失败，就只显示背景
        
        # 5. 把声音加上去
        video = video_part.set_audio(audio)
        clips.append(video)
        
    # 6. 把所有片段拼接成一个长视频
    final = concatenate_videoclips(clips)
    
    # 7. 导出最终文件
    out_path = "output/final_video.mp4"
    final.write_videofile(out_path, fps=24)
    
    return out_path