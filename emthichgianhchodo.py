# -*- coding: utf-8 -*-
"""Giao dien lyric terminal: gom ten bai, loi va END trong mot khung ben trai, dong bo nhip nhac."""
import os
import sys
import time

color_stops = [
    (46, 204, 113), (241, 196, 15), (230, 126, 34),
    (231, 76, 60), (155, 89, 182), (52, 152, 219),
]
RESET = "\033[0m"
BOLD = "\033[1m"
SONG_TITLE = "EM THICH GI ANH CHO DO"

# (noi_dung_loi, thoi_diem_bat_dau_giay, thoi_diem_ket_thuc_giay)
lyrics_timeline = [
    ("Em thích gì anh cho đó", 2.0, 3.8),
    ("Em thích Bentley anh vẫn cho", 3.8, 5.6),
    ("Em thích Villa anh vẫn lo - Cho đến LV anh cũng có", 5.6, 8.8),
    ("Chỉ cần em chơi với anh là cả thế giới này thuộc về em", 8.8, 12.1),
    ("Chỉ cần em đi với anh là những vấn đề của em anh dẹp", 12.1, 15.6),
    ("Nhưng em ơi đó là nếu đó là mơ em vẫn rất kêu", 15.6, 19.0),
    ("Thằng cường nó đi với em trong Ferrari còn anh thì đeo", 19.0, 22.3),
    ("Anh lớn lên từ đường phố chứ xe hơi không có đường vô", 22.3, 25.5),
    ("Chờ công nhân ăn mì bằng xô", 25.5, 27.1),
    ("Mỗi khi mưa xuống hứng nước bằng tô", 27.1, 29.2),
]

title_delay = 0.03


def color_at(ratio):
    ratio = max(0.0, min(1.0, ratio))
    if ratio >= 1:
        return color_stops[-1]
    scaled = ratio * (len(color_stops) - 1)
    index = int(scaled)
    frac = scaled - index
    a, b = color_stops[index], color_stops[index + 1]
    return tuple(int(a[i] + (b[i] - a[i]) * frac) for i in range(3))


def gradient_text(text, delay=0.0, bold=False, max_duration=None):
    """In tung ky tu theo gradient; neu co max_duration thi tu can toc do cho khop thoi gian."""
    if not text:
        print()
        return

    if max_duration is not None and max_duration > 0:
        # Giu mot khoang dem nho (0.12s) cuoi cau de de nhin truoc khi sang cau moi
        usable_time = max(0.05, max_duration - 0.12)
        delay = usable_time / max(1, len(text))

    t0 = time.perf_counter()
    for i, ch in enumerate(text):
        r, g, b = color_at(i / max(1, len(text) - 1))
        style = BOLD if bold else ""
        sys.stdout.write(f"{style}\033[38;2;{r};{g};{b}m{ch}{RESET}")
        sys.stdout.flush()
        if delay > 0 and i < len(text) - 1:
            time.sleep(delay)

    if max_duration is not None:
        elapsed = time.perf_counter() - t0
        remaining = max_duration - elapsed
        if remaining > 0:
            time.sleep(remaining)
    print()


def main():
    os.system("")  # bat ANSI color tren Windows Terminal/VS Code
    os.system("cls" if os.name == "nt" else "clear")

    content_width = max(
        len(SONG_TITLE) + 6,
        max(len(line) for line, _, _ in lyrics_timeline) + 2,
        12,
    )
    border = "═" * content_width

    print(border)
    gradient_text("🎵 " + SONG_TITLE + " 🎵", title_delay, bold=True)
    print(border)
    print()

    start_anchor = time.perf_counter()

    for idx, (line, start_sec, end_sec) in enumerate(lyrics_timeline):
        now = time.perf_counter() - start_anchor
        if now < start_sec:
            time.sleep(start_sec - now)

        current_time = time.perf_counter() - start_anchor
        # Neu bi tre nhip so voi moc start_sec, rut gon thoi luong cau cho kip end_sec
        effective_start = max(start_sec, current_time)
        duration = max(0.25, end_sec - effective_start)

        gradient_text(line, bold=True, max_duration=duration)

    print()
    print(border)
    gradient_text("♪  END  ♪", 0.03, bold=True)
    print(border)


if __name__ == "__main__":
    main()
