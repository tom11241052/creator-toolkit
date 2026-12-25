#!/usr/bin/env python3
"""SRT 字幕清洗: 合并过短碎句、去语气词、统一标点。"""
import re, sys

FILLERS = ["嗯", "啊", "呃", "那个", "就是说"]

def parse(text):
    blocks = re.split(r"\n\s*\n", text.strip())
    cues = []
    for b in blocks:
        lines = b.strip().splitlines()
        if len(lines) >= 3 and "-->" in lines[1]:
            cues.append([lines[1].strip(), " ".join(lines[2:]).strip()])
    return cues

def clean(cues, min_len=6):
    out = []
    for ts, txt in cues:
        for f in FILLERS:
            txt = txt.replace(f, "")
        txt = re.sub(r"\s+", "", txt).strip("，。")
        if not txt:
            continue
        if out and len(out[-1][1]) < min_len:
            out[-1][1] += txt
            out[-1][0] = out[-1][0].split("-->")[0] + "--> " + ts.split("-->")[1].strip()
        else:
            out.append([ts, txt])
    return out

if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    cues = clean(parse(open(src, encoding="utf-8").read()))
    with open(dst, "w", encoding="utf-8") as f:
        for i, (ts, txt) in enumerate(cues, 1):
            f.write(f"{i}\n{ts}\n{txt}\n\n")
    print(f"{len(cues)} cues -> {dst}")
