#!/usr/bin/env python3
"""本地口播转写: SenseVoice (sherpa-onnx) 离线 ASR, 输出带时间戳文案 json。"""
import json, os, subprocess, sys, wave

MODEL = os.environ.get("SENSEVOICE_MODEL",
    os.path.expanduser("~/models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17"))

def transcribe(path):
    import numpy as np
    import sherpa_onnx
    from zhconv import convert
    wav = path + ".16k.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", path,
                    "-ar", "16000", "-ac", "1", wav], check=True)
    w = wave.open(wav); n, sr = w.getnframes(), w.getframerate()
    samples = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    w.close(); os.remove(wav)
    rec = sherpa_onnx.OfflineRecognizer.from_sense_voice(
        model=os.path.join(MODEL, "model.int8.onnx"),
        tokens=os.path.join(MODEL, "tokens.txt"),
        num_threads=4, use_itn=True, language="zh")
    segs, step = [], sr * 30
    for i in range(0, len(samples), step):
        s = rec.create_stream(); s.accept_waveform(sr, samples[i:i + step])
        rec.decode_stream(s)
        segs.append({"start": i / sr, "end": min((i + step) / sr, n / sr),
                     "text": convert(s.result.text.strip(), "zh-cn")})
    return segs

if __name__ == "__main__":
    for p in sys.argv[1:]:
        segs = transcribe(p)
        out = os.path.splitext(p)[0] + ".transcript.json"
        json.dump(segs, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print(p, "->", out, f"{sum(len(s['text']) for s in segs)} chars")
