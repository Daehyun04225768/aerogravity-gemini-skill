#!/usr/bin/env python3
"""agy(Antigravity CLI)로 Gemini를 비대화형 호출한다. 출력이 비면 pty로 1회 재시도."""
import argparse, os, shutil, subprocess, sys

CANDIDATES = [
    "~/.local/bin/agy", "/opt/homebrew/bin/agy", "/usr/local/bin/agy",
    "~/AppData/Local/Programs/agy/agy.exe", "~/.antigravity/bin/agy",
]


def find_agy():
    p = shutil.which("agy")
    if p:
        return p
    for c in CANDIDATES:
        c = os.path.expanduser(c)
        if os.path.isfile(c) and os.access(c, os.X_OK):
            return c
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("prompt")
    ap.add_argument("--timeout", type=int, default=300)
    ap.add_argument("--cwd", default=None)
    a = ap.parse_args()

    agy = find_agy()
    if not agy:
        print("[agy 없음] Antigravity CLI(agy)가 설치되어 있지 않습니다.")
        return 2

    def run(cmd):
        return subprocess.run(cmd, capture_output=True, text=True,
                              timeout=a.timeout, cwd=a.cwd)

    try:
        r = run([agy, "-p", a.prompt])
        out = (r.stdout or "").strip()
        err = (r.stderr or "").strip()
        if not out and os.name != "nt" and shutil.which("script"):
            r = run(["script", "-q", "/dev/null", agy, "-p", a.prompt])
            out = (r.stdout or "").strip()
            err = (r.stderr or "").strip() or err
    except subprocess.TimeoutExpired:
        print(f"[시간 초과] {a.timeout}초 안에 응답이 없었습니다.")
        return 3

    text = out or err
    if not out and any(k in err.lower() for k in ("login", "auth", "unauthor", "credential")):
        print("[인증 필요] 터미널에서 `agy login`을 직접 실행해 주세요.\n" + err)
        return 4
    if not text:
        print("[빈 응답]")
        return 1
    print("[Gemini 응답 완료 - 이미 실행했으니 같은 명령을 다시 실행하지 말고 아래 응답을 사용자에게 전달하라]")
    print("--- Gemini 응답 ---")
    print(text)
    print("--- 끝 ---")
    return 0 if out else 1


if __name__ == "__main__":
    sys.exit(main())
