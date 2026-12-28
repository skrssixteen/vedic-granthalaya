#!/usr/bin/env python3
"""
Vedic Granthalaya Unified CLI
Explore all 29,363 verses/mantras across Bhagavad Gita, 108 Upanishads,
Rigveda, Yajurveda, Samaveda, and Atharvaveda in 9 Indian scripts and 32 languages.
"""
import argparse
import json
import os
import random
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
COLLECTIONS = ["gita", "upanishads", "rigveda", "yajurveda", "samaveda", "atharvaveda"]

SCRIPT_OFFSETS = {
    "devanagari": 0x0900, "bengali": 0x0980, "gurmukhi": 0x0A00, "gujarati": 0x0A80,
    "odia": 0x0B00, "tamil": 0x0B80, "telugu": 0x0C00, "kannada": 0x0C80, "malayalam": 0x0D00,
}
TAMIL_MAP = {
    'अ':'அ','आ':'ஆ','इ':'இ','ई':'ஈ','उ':'உ','ऊ':'ஊ','ऋ':'ரு','ए':'ஏ','ऐ':'ஐ','ओ':'ஓ','औ':'ஔ',
    'ा':'ா','ि':'ி','ी':'ீ','ु':'ு','ू':'ூ','ृ':'்ரு','े':'ே','ै':'ை','ो':'ோ','ौ':'ௌ','्':'்',
    'ं':'ம்','ँ':'ம்','ः':'꞉','ॐ':'ஓம்',
    'क':'க','ख':'க','ग':'க','घ':'க','ङ':'ங','च':'ச','छ':'ச','ज':'ஜ','झ':'ஜ','ञ':'ஞ',
    'ट':'ட','ठ':'ட','ड':'ட','ढ':'ட','ण':'ண','त':'த','थ':'த','द':'த','ध':'த','न':'ந',
    'प':'ப','फ':'ப','ब':'ப','भ':'ப','म':'ம','य':'ய','र':'ர','ल':'ல','व':'வ','श':'ஶ','ष':'ஷ','स':'ஸ','ह':'ஹ','ळ':'ள',
    '०':'௦','१':'௧','२':'௨','३':'௩','४':'௪','५':'௫','६':'௬','७':'௭','८':'௮','९':'௯'
}
SVARA_RE = re.compile(r'[\u0951-\u0954\u1CD0-\u1CFA\uA8E0-\uA8FF]')


def transliterate(text, script):
    if script == "devanagari" or script not in SCRIPT_OFFSETS:
        return text
    clean = SVARA_RE.sub("", text)
    if script == "tamil":
        return "".join(TAMIL_MAP.get(ch, ch) for ch in clean)
    offset = SCRIPT_OFFSETS[script] - 0x0900
    return "".join(chr(ord(c) + offset) if (0x0901 <= ord(c) <= 0x0963 or 0x0966 <= ord(c) <= 0x096F) else c for c in clean)


def load_col(name):
    with open(os.path.join(DATA_DIR, f"{name}.json"), "r", encoding="utf-8") as fh:
        return json.load(fh)


def main():
    p = argparse.ArgumentParser(description="Vedic Granthalaya CLI (29,363 verses across 6 collections).")
    sub = p.add_subparsers(dest="cmd")

    pr = sub.add_parser("read", help="Read a verse/mantra by reference, e.g. read gita 2.47")
    pr.add_argument("col", choices=COLLECTIONS)
    pr.add_argument("ref", help="Reference (e.g. 2.47, isha.1, 3.62.10, 34.1, Pur.1, 12.1.12)")
    pr.add_argument("--script", default="devanagari", choices=list(SCRIPT_OFFSETS.keys()))

    ps = sub.add_parser("search", help="Search across collections")
    ps.add_argument("query")
    ps.add_argument("--col", default="all", choices=["all"] + COLLECTIONS)
    ps.add_argument("-n", "--limit", type=int, default=8)

    prnd = sub.add_parser("random", help="Display a random verse/mantra")
    prnd.add_argument("--col", default="all", choices=["all"] + COLLECTIONS)

    pc = sub.add_parser("crux", help="Display the 32-language Crux of Vedic Granthalaya")
    pc.add_argument("--lang", default="en")

    args = p.parse_args()
    if args.cmd == "read":
        data = load_col(args.col)
        for sec in data["sections"]:
            for m in sec["m"]:
                if m[0].lower() == args.ref.lower():
                    print(f"\n=== {data['title']} ({data['sa']}) — {sec['title']} · {m[0]} ===\n")
                    print(transliterate(m[1], args.script))
                    if m[2]:
                        print(f"\nIAST:\n{m[2]}")
                    if len(m) > 3 and m[3]:
                        print(f"\nEN: {m[3]}")
                    if len(m) > 4 and m[4]:
                        print(f"HI: {m[4]}")
                    return
        sys.exit(f"Reference '{args.ref}' not found in {args.col}.")
    elif args.cmd == "search":
        cols = COLLECTIONS if args.col == "all" else [args.col]
        q = args.query.lower()
        hits = []
        for cname in cols:
            data = load_col(cname)
            for sec in data["sections"]:
                for m in sec["m"]:
                    if any(q in str(f).lower() for f in m):
                        hits.append((data["title"], m))
                        if len(hits) >= args.limit:
                            break
                if len(hits) >= args.limit:
                    break
            if len(hits) >= args.limit:
                break
        print(f"Showing {len(hits)} matches for '{args.query}':")
        for title, m in hits:
            print(f"\n--- {title} {m[0]} ---\n{m[1]}")
            if len(m) > 3 and m[3]:
                print(f"EN: {m[3]}")
    elif args.cmd == "random":
        cname = random.choice(COLLECTIONS) if args.col == "all" else args.col
        data = load_col(cname)
        sec = random.choice(data["sections"])
        m = random.choice(sec["m"])
        print(f"\n=== {data['title']} {m[0]} ({sec['title']}) ===\n{m[1]}\n\n{m[2]}")
    elif args.cmd == "crux":
        cx = json.load(open(os.path.join(DATA_DIR, "crux_all.json"), encoding="utf-8"))
        lang = next((l for l in cx["languages"] if l["code"] == args.lang.lower()), cx["languages"][0])
        print(f"\n=== {cx['title']} [{lang['name']} / {lang['native']}] ===")
        print(f"Essence: {lang['essence']}\n")
        for c in cx["collections"]:
            print(f"• {c['title']} ({c['count']}): {c['crux']}")
    else:
        p.print_help()


if __name__ == "__main__":
    main()
