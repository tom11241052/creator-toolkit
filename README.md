# creator-toolkit

短视频创作者的本地小工具集：口播转写、字幕清洗，全部离线运行，不上传数据。

## 工具

- `transcribe.py` — 本地语音转文字（SenseVoice / sherpa-onnx），把自己录的口播视频/音频转成带时间戳的文案，方便改稿和做字幕
- `srt_clean.py` — SRT 字幕清洗：合并碎句、去掉语气词、统一标点

## 用法

```bash
pip install sherpa-onnx zhconv numpy
python transcribe.py my-voiceover.mp4
python srt_clean.py input.srt output.srt
```

## 说明

个人自用工具的开源整理，欢迎提 issue。
