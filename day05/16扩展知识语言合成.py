import edge_tts
import asyncio
from playsound import playsound

async def generate_speech_with_options(text,output):
    voice = edge_tts.Communicate(
        text=text,
        voice="zh-CN-XiaoxiaoNeural",
        rate="-10%",  # 语速加快5%（"-10%"为减慢）
        volume="+20%"  # 音量提高20%
    )
    await voice.save(output+".mp3")
    print("带参数的语音生成完成！")

asyncio.run(generate_speech_with_options("落魄谷中寒风吹， 春秋蝉鸣 少年归。 荡魂山处 石人泪， 定仙游走 魔向北。 逆流河上，万仙退，爱情不笛，坚持泪。 宿命天成命中败，仙尊悔而我不悔。","yy_wan3"))

playsound("yy_wan3.mp3")






