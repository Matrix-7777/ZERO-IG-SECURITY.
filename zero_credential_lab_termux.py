#!/usr/bin/env python3
"""
ZERO Credential Lab - Termux edition
Generates synthetic test usernames/passwords locally.
It does not connect to Instagram or any other service.
"""

import csv
import secrets
import string
import time
from pathlib import Path

WORDS = [
    "shadow", "matrix", "nova", "ghost", "storm", "pixel",
    "nexus", "phantom", "zero", "vortex", "comet", "cipher",
    "orbit", "echo", "blaze", "raven", "quantum", "neon"
]
SYMBOLS = "!@#$%&*_-"
OUTPUT = Path("zero_test_credentials.csv")


def make_username():
    return (
        f"{secrets.choice(WORDS)}_"
        f"{secrets.choice(WORDS)}"
        f"{secrets.randbelow(1_000_000):06d}"
    )


def make_password(length):
    alphabet = string.ascii_letters + string.digits + SYMBOLS
    chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(SYMBOLS),
    ]
    chars.extend(secrets.choice(alphabet) for _ in range(length - 4))
    secrets.SystemRandom().shuffle(chars)
    return "".join(chars)


def main():
    print("=" * 42)
    print("        ZERO CREDENTIAL LAB")
    print("         TERMUX EDITION")
    print("=" * 42)
    print("مولّد بيانات تجريبية محلية فقط.")
    print("لا يتصل بإنستغرام ولا يجرّب تسجيل الدخول.")
    print()

    raw = input("طول كلمة المرور (12-128) [20]: ").strip()
    length = int(raw) if raw else 20
    if not 12 <= length <= 128:
        print("خطأ: اختر طولاً بين 12 و128.")
        return

    raw_batch = input("عدد السجلات في كل دفعة [100]: ").strip()
    batch_size = int(raw_batch) if raw_batch else 100
    if not 1 <= batch_size <= 10000:
        print("خطأ: حجم الدفعة يجب أن يكون بين 1 و10000.")
        return

    print(f"\nسيتم الحفظ في: {OUTPUT.resolve()}")
    print("التوليد مستمر حتى تضغط Ctrl+C للإيقاف.\n")

    total = 0
    new_file = not OUTPUT.exists() or OUTPUT.stat().st_size == 0

    try:
        with OUTPUT.open("a", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            if new_file:
                writer.writerow(["synthetic_username", "synthetic_password"])

            while True:
                rows = [
                    [make_username(), make_password(length)]
                    for _ in range(batch_size)
                ]
                writer.writerows(rows)
                f.flush()
                total += len(rows)
                print(f"\rتم إنشاء وحفظ: {total:,} سجل", end="", flush=True)
                time.sleep(0.05)

    except KeyboardInterrupt:
        print(f"\n\nتم الإيقاف. إجمالي السجلات في هذه الجلسة: {total:,}")
        print(f"الملف: {OUTPUT.resolve()}")


if __name__ == "__main__":
    main()
