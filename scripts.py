import os
import re
import socket
import time
from collections import Counter
from pathlib import Path

if_file = "/home/data/IF.txt"
ar_file = "/home/data/AlwaysRememberUsThisWay.txt"
output_file = "/home/data/output/result.txt"

def read_file(filepath):
    f = open(filepath, "r", encoding="utf-8", errors="ignore")
    content = f.read()
    f.close()
    return content

def get_words(text):
    text = text.lower()
    text = text.replace("\u2019", "'")
    text = re.sub(r"[^a-z0-9'\s]", " ", text)
    words = text.split()
    return words

def get_words_split_contractions(text):
    words = get_words(text)
    result = []
    for word in words:
        parts = word.split("'")
        for part in parts:
            if part != "":
                result.append(part)
    return result

def top3(words):
    counts = Counter(words)
    sorted_words = sorted(counts.items(), key=lambda x: (-x[1], x[0]))
    return sorted_words[:3]

def get_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        pass
    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        return ip
    except:
        pass
    return "Could not determine IP"

if_text = read_file(if_file)
ar_text = read_file(ar_file)

if_words = get_words(if_text)
ar_words = get_words(ar_text)

if_count = len(if_words)
ar_count = len(ar_words)
total = if_count + ar_count

if_top3 = top3(if_words)

ar_words_split = get_words_split_contractions(ar_text)
ar_top3 = top3(ar_words_split)

ip = get_ip()

Path("/home/data/output").mkdir(parents=True, exist_ok=True)

lines = []
lines.append("Word count in IF.txt: " + str(if_count))
lines.append("Word count in AlwaysRememberUsThisWay.txt: " + str(ar_count))
lines.append("Grand total word count: " + str(total))
lines.append("")
lines.append("Top 3 words in IF.txt:")
for word, count in if_top3:
    lines.append("  " + word + ": " + str(count))
lines.append("")
lines.append("Top 3 words in AlwaysRememberUsThisWay.txt (contractions handled):")
for word, count in ar_top3:
    lines.append("  " + word + ": " + str(count))
lines.append("")
lines.append("Container IP address: " + ip)

output = "\n".join(lines)

out = open(output_file, "w", encoding="utf-8")
out.write(output)
out.close()

print(output)

keep_alive = os.getenv("KEEP_ALIVE_SECONDS")
if keep_alive:
    time.sleep(int(keep_alive))
