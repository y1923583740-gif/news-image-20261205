#!/usr/bin/env python3
"""Deterministic renderer for the make.fun bounty
'Sum up 5 December's world news in one image' (news-image-20261205).

Reads no network, uses no randomness and no current time: the same input
always produces the same bytes. Writes a 1024x1024 PNG to /output/entry.png
(when /output exists) or ./entry.png otherwise.

News content: Saturday 5 December 2026, FULL-DAY EDITION (final) - compiled
from AP, Reuters, AFP and UN reporting dated 5 Dec 2026, refreshed on the
morning of 6 Dec 2026 with the complete day's news.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png" if os.path.isdir("/output") else "entry.png"

PAPER = (247, 243, 234)
INK = (18, 18, 18)
GREY = (90, 86, 78)
RED = (178, 34, 34)
RULE = (18, 18, 18)
TAG_BG = (18, 18, 18)
TAG_FG = (247, 243, 234)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


STORIES = [
    {
        "tag": "UNITED STATES \u00b7 JUSTICE",
        "head": "Fort Hood shooter executed by firing squad",
        "body": "Nidal Hasan, who killed 13 people at Fort Hood in 2009, was executed by firing squad on Saturday after the Supreme Court refused to halt it.",
        "why": "The first US military firing-squad execution in decades.",
    },
    {
        "tag": "CHINA \u00b7 DISASTER",
        "head": "Tunnel fire in China kills 26",
        "body": "A truck tyre caught fire in a Fujian expressway tunnel, trapping a bus behind it; 26 people died in the smoke-filled bore.",
        "why": "The world's deadliest road tunnel fire in years.",
    },
    {
        "tag": "INDONESIA \u00b7 UNREST",
        "head": "Papua riots kill 62",
        "body": "Riots over Papua self-rule left 62 dead and 69 injured after false reports of student deaths spread online.",
        "why": "Disinformation lit the fuse; decades of grievance did the rest.",
    },
    {
        "tag": "RUSSIA \u00b7 NUCLEAR",
        "head": "Blast kills 5 at nuclear arms centre",
        "body": "An explosion at Russia's main nuclear weapons research centre killed five people; officials said no radiation leaked.",
        "why": "A rare deadly accident at the heart of Russia's arsenal.",
    },
    {
        "tag": "PAKISTAN \u00b7 ATTACK",
        "head": "Gunmen kill 5, seize hostages at mine",
        "body": "Gunmen attacked a mining camp in Balochistan, killing five people and taking about two dozen hostage.",
        "why": "Separatists strike at the heart of a flagship mining project.",
    },
    {
        "tag": "UNITED STATES \u00b7 IRAN WAR",
        "head": "F-16 crashes over Strait of Hormuz",
        "body": "A US F-16 fighter jet went down over the Strait of Hormuz; the pilot was rescued and is in great shape, Trump said.",
        "why": "A crash in the world's most watched waterway, mid-war.",
    },
    {
        "tag": "UNITED STATES \u00b7 ECONOMY",
        "head": "US employers cut 6,000 jobs in November",
        "body": "Employers shed 6,000 jobs as hiring stalled, yet the jobless rate fell.",
        "why": "A split signal for the Fed ahead of its next rate decision.",
    },
    {
        "tag": "MARKETS \u00b7 AI",
        "head": "AI stocks drag Wall Street lower again",
        "body": "Nvidia and other AI shares fell on Friday, dragging Wall Street down even as most stocks rose.",
        "why": "The AI boom meets a sceptical market into year-end.",
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 56
    cw = W - 2 * mx

    # Masthead
    y = 34
    f_title = font(SERIF_B, 58)
    d.text((mx, y), "THE WORLD IN ONE DAY", font=f_title, fill=INK)
    y += 76
    f_date = font(SANS_B, 24)
    d.text((mx, y), "SATURDAY, 5 DECEMBER 2026  \u00b7  8 STORIES, ONE PLANET", font=f_date, fill=RED)
    y += 40
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=3)
    y += 14

    # Lead story (big)
    s = STORIES[0]
    f_tag = font(SANS_B, 19)
    tw = d.textlength(s["tag"], font=f_tag) + 16
    d.rectangle([mx, y, mx + tw, y + 28], fill=TAG_BG)
    d.text((mx + 8, y + 4), s["tag"], font=f_tag, fill=TAG_FG)
    y += 40
    y = draw_wrapped(d, mx, y, s["head"], font(SERIF_B, 38), cw, INK, 46)
    y += 6
    y = draw_wrapped(d, mx, y, s["body"], font(SERIF, 23), cw, INK, 31)
    y += 4
    y = draw_wrapped(d, mx, y, "WHY IT MATTERS: " + s["why"], font(SANS_B, 20), cw, RED, 27)
    y += 12
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 14

    # Second story
    s = STORIES[1]
    tw = d.textlength(s["tag"], font=f_tag) + 16
    d.rectangle([mx, y, mx + tw, y + 28], fill=TAG_BG)
    d.text((mx + 8, y + 4), s["tag"], font=f_tag, fill=TAG_FG)
    y += 38
    y = draw_wrapped(d, mx, y, s["head"], font(SERIF_B, 28), cw, INK, 34)
    y += 4
    y = draw_wrapped(d, mx, y, s["body"] + "  " + "WHY IT MATTERS: " + s["why"], font(SERIF, 21), cw, INK, 28)
    y += 10
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 12

    # Briefs: two columns, three rows
    col_w = (cw - 28) // 2
    f_btag = font(SANS_B, 16)
    f_bhead = font(SERIF_B, 20)
    f_bbody = font(SERIF, 16)
    start_y = y
    for i, s in enumerate(STORIES[2:]):
        col = i % 2
        row = i // 2
        x = mx + col * (col_w + 28)
        yy = start_y + row * 122
        tw = d.textlength(s["tag"], font=f_btag) + 12
        d.rectangle([x, yy, x + tw, yy + 24], fill=TAG_BG)
        d.text((x + 6, yy + 4), s["tag"], font=f_btag, fill=TAG_FG)
        yy += 30
        yy = draw_wrapped(d, x, yy, s["head"], f_bhead, col_w, INK, 24)
        yy += 2
        draw_wrapped(d, x, yy, s["body"], f_bbody, col_w, GREY, 20)
    y = start_y + 3 * 122 + 4
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 8
    d.text((mx, y), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 CCTV/Xinhua  |  Full-day edition: summarised from reports of 5 Dec 2026",
           font=font(SANS, 15), fill=GREY)

    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
