# aerogravity-gemini-skill

**Aerogravity에서 `/gemini`로 Gemini를 부르는 스킬.**
Google AI 유료 구독이 있다면, Claude 데스크탑에서 `/gemini`를 쓰던 것과 같은 방식으로 Aerogravity 채팅에서 Gemini에게 질문·작업을 맡길 수 있습니다.

## 동작 방식
```
Aerogravity 채팅:  /gemini 이 코드 리뷰해줘
   └─ 모델이 스킬 실행 → python3 gemini_ask.py "<요청>"
        └─ Antigravity CLI:  agy -p "<요청>"   (구독 계정으로 로그인된 상태)
             └─ Gemini 응답 → 채팅에 전달
```
- API 키를 앱에 넣지 않습니다. **`agy`에 로그인된 구독 계정**으로 동작합니다.
- 스킬은 얇은 래퍼(`gemini_ask.py`) 하나뿐입니다. 시간 초과(기본 300초), 빈 출력 시 pty 재시도, 로그인 필요·`agy` 없음 상태를 구분해 알려 줍니다.

## 준비물 (자동 설치 안 됨)
1. **Aerogravity** (스킬 폴더 `~/.aerogravity/skills/` 지원 버전)
2. **Antigravity CLI(`agy`)** 설치
3. 터미널에서 직접 로그인: `agy login` — 로그인은 사용자가 직접 해야 합니다.
4. Python 3

> 이 스킬은 `agy`에 로그인된 계정의 사용 한도·약관을 그대로 따릅니다. 구독 등급에 따른 모델·한도는 Google 쪽 정책입니다.

## 설치
```bash
git clone https://github.com/Daehyun04225768/aerogravity-gemini-skill.git
cd aerogravity-gemini-skill
./install.sh
```
수동 설치(Windows 포함): `skill/gemini/` 폴더를 `~/.aerogravity/skills/gemini/`로 복사합니다.
Aerogravity가 새 대화마다 스킬 목록을 다시 읽으므로 재시작은 필요 없습니다.

## 사용
Aerogravity 채팅에 입력합니다.
```
/gemini 한 단어로 답해: 안녕
제미나이에게 물어봐 이 에러 원인이 뭐야
```
정상이면 모델이 스킬을 **한 번** 실행하고, 아래 형식의 결과를 받아 전달합니다.
```
[Gemini 응답 완료 - ...]
--- Gemini 응답 ---
안녕
--- 끝 ---
```
직접 실행해 볼 수도 있습니다.
```bash
python3 ~/.aerogravity/skills/gemini/scripts/gemini_ask.py "요청" [--timeout 300] [--cwd <폴더>]
```

## 문제 해결
| 증상 | 원인·해결 |
|---|---|
| `[agy 없음]` | Antigravity CLI 미설치 → 설치 후 재시도 |
| `[인증 필요]` | 터미널에서 `agy login` 직접 실행 |
| `[시간 초과]` | `--timeout` 늘리기 |
| 같은 명령이 여러 번 실행됨 | 소형 로컬 모델이 결과를 못 알아본 경우. 1.0.1부터 완료 표지로 줄였지만, 모델에 따라 남을 수 있음 |
| 모델이 "도구가 없다"고 답함 | 스킬 폴더 위치(`~/.aerogravity/skills/gemini/SKILL.md`) 확인 |

## 주의
- **기밀·개인정보·고객 데이터는 Gemini로 보내지 마세요.** 요청 내용은 Google로 전송됩니다.
- Gemini 결과는 초안으로 취급하고 사실은 별도로 검증하세요.
- `agy`가 파일을 수정하는 도구를 쓸 수 있으므로 읽기 전용 질의 위주로 쓰는 것을 권장합니다.

## 구조
```
skill/gemini/
  SKILL.md              에이전트용 사용법
  .version              스킬 버전 (Aerogravity가 갱신 판단에 사용)
  scripts/gemini_ask.py agy 호출 래퍼
install.sh              ~/.aerogravity/skills 로 설치
```

## 버전
[CHANGELOG.md](CHANGELOG.md) 참고. 현재 **v1.0.1**.

## 라이선스
[MIT](LICENSE)
