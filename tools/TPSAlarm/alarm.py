import datetime as dt
import os
import sys
import time

import pygame

MUSIC_PATH = r"D:\\Projects\\main\\tools\\TPSAlarm\\sound.mp3"


def ask_int(label, low, high):
    while True:
        raw = input(label).strip()
        if raw.isdigit() and low <= int(raw) <= high:
            return int(raw)
        print(f"Vui lòng nhập số nguyên từ {low} đến {high}.")


def main():
    if not os.path.isfile(MUSIC_PATH):
        print(f"Không tìm thấy file nhạc: {MUSIC_PATH}")
        return 1

    try:
        hour = ask_int("Nhập giờ [0 - 23]: ", 0, 23)
        minute = ask_int("Nhập phút [0-59]: ", 0, 59)
    except (KeyboardInterrupt, EOFError):
        print("\nĐã hủy.")
        return 0

    now = dt.datetime.now()
    target = now.replace(hour=hour, minute=minute, second=0, microsecond=0)
    if target <= now:
        target += dt.timedelta(days=1)

    print(f"Đã đặt báo thức lúc {target:%H:%M %d/%m/%Y}. Nhấn Ctrl+C để hủy.")

    try:
        while True:
            remaining = (target - dt.datetime.now()).total_seconds()
            if remaining <= 0:
                break
            h, rem = divmod(int(remaining), 3600)
            m, s = divmod(rem, 60)
            print(f"\rCòn {h:02d}:{m:02d}:{s:02d} ...", end="", flush=True)
            time.sleep(min(0.5, remaining))
    except KeyboardInterrupt:
        print("\nĐã hủy báo thức.")
        return 0

    print("\nĐẾN GIỜ RỒI!")
    pygame.mixer.init()
    pygame.mixer.music.load(MUSIC_PATH)
    pygame.mixer.music.play(loops=-1)
    try:
        input("Nhấn Enter để tắt báo thức... ")
    except (KeyboardInterrupt, EOFError):
        pass
    finally:
        pygame.mixer.music.stop()
        pygame.mixer.quit()
    print("Đã tắt báo thức.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
