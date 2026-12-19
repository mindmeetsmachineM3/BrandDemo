"""Makes a short sample in several voices so you can listen and choose. Output: samples/*.mp3 (Gemini voices need GEMINI_API_KEY)."""
import asyncio, os, subprocess
from pathlib import Path
import voice
from ff import FFMPEG

TEXT = "Namaste dosto! Aaj ka topic hai: lead kya hota hai? Follower sirf follow karta hai, lekin lead woh hai jo aapke kaam mein interest dikhata hai. Chaliye shuru karte hain."
GEMINI = ["Orus", "Charon", "Algenib", "Fenrir", "Puck", "Iapetus", "Achird", "Algieba", "Umbriel", "Alnilam", "Schedar", "Rasalgethi"]
EDGE = ["en-IN-PrabhatNeural", "hi-IN-MadhurNeural", "en-IN-NeerjaNeural", "hi-IN-SwaraNeural"]
out = Path("samples"); out.mkdir(exist_ok=True)


def mp3(src, name):
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", str(src), "-b:a", "128k", str(out / f"{name}.mp3")], check=True)


for v in GEMINI:
    try:
        voice.VOICE = v
        voice.gemini(TEXT, out / "tmp.wav"); mp3(out / "tmp.wav", f"gemini_{v}"); print("ok", v)
    except Exception as e:
        print("FAILED", v, str(e)[:150])
try:
    import edge_tts
    async def go():
        for v in EDGE:
            await edge_tts.Communicate(TEXT, v).save(str(out / f"edge_{v}.mp3")); print("ok", v)
    asyncio.run(go())
except Exception as e:
    print("edge failed", str(e)[:150])
(out / "tmp.wav").unlink(missing_ok=True)
