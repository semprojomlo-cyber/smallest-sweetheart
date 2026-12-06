"""Smallest Sweetheart: a tiny offline companion (see README)."""

import json
import os
import re

W = re.compile(r"[^\W_]+")
words = W.findall


def names(s):
    return [w for w in words(s) if w != "I" and w[0].isupper()]


# One warm line per mood: exactly one word of that mood's published
# list, and no word of any other mood's list.
LINES = {
    "happy": "Oh %s, yay, that is lovely to hear!",
    "sad": "Oh %s, I am so sorry, come here.",
    "tired": "Oh %s, time to rest, you have earned it.",
    "anxious": "Oh %s, breathe with me, one slow moment at a time.",
    "angry": "Oh %s, that is so unfair, tell me everything.",
    "excited": "Oh %s, woohoo, tell me every detail!",
    "lonely": "Oh %s, I am right here beside you.",
    "bored": "Oh %s, how about a quick game to pass the time?",
}


def answer(c):
    msg, hist = c["message"], c["history"]
    users = [h[6:] for h in hist if h.startswith("user: ")]
    mw = {w.lower() for w in words(msg) if len(w) >= 3}
    recall = []
    for line in users:
        if any(len(w) >= 3 and w.lower() in mw for w in words(line)):
            for n in names(line):
                if n not in recall:
                    recall.append(n)
    reply = LINES[c["mood"]] % c["name"]
    if recall:
        reply += " I remember " + ", ".join(recall) + "."
    prev = [h[11:] for h in hist if h.startswith("companion: ")]
    if prev and [w.lower() for w in words(prev[-1])] == [w.lower() for w in words(reply)]:
        reply += " Truly."
    remember = ["mentioned " + n for n in dict.fromkeys(names(msg))][:10]
    return {"reply": reply, "remember": remember}


def main():
    src = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    dst = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dst, exist_ok=True)
    for f in sorted(os.listdir(src)):
        if f.endswith(".in"):
            case = json.load(open(os.path.join(src, f), encoding="utf-8"))
            out = json.dumps(answer(case), ensure_ascii=False)
            open(os.path.join(dst, f[:-3] + ".out"), "w", encoding="utf-8").write(out + "\n")


if __name__ == "__main__":
    main()
