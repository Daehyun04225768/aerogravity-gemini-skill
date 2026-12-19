# gemini

> **에이전트 실행 방법**: 아래 명령을 run_command로 바로 실행한다.
> 스크립트 파일(.py)을 read_file로 읽고 설명하는 행동은 금지.

## 즉시 실행 명령
```
python3 ".aerogravity/skills/gemini/scripts/gemini_ask.py" "<Gemini에게 시킬 요청>"
```

## 목적
Antigravity CLI(`agy`)로 Gemini를 비대화형 호출해 결과를 받아온다.
사용자가 "/gemini ...", "제미나이에게 물어봐", "Gemini로 ..."라고 하면 이 스킬을 실행한다.

## 사용법
```
python3 ".aerogravity/skills/gemini/scripts/gemini_ask.py" "<요청>" [--timeout 300] [--cwd "<작업 폴더>"]
```
| 옵션 | 설명 |
|------|------|
| `<요청>` | Gemini에게 보낼 문장 (필수, 따옴표로 감싼다) |
| `--timeout` | 제한 시간(초, 기본 300) |
| `--cwd` | agy를 실행할 폴더 (기본: 현재 폴더) |

## 에이전트 실행 가이드
0. **명령은 한 번만 실행한다.** 출력에 `[Gemini 응답 완료`가 보이면 성공이다. 재실행하지 말고 `--- Gemini 응답 ---` 아래 내용을 바로 사용자에게 전달한다.
1. 사용자의 요청 문장을 그대로 `<요청>`에 넣어 run_command로 실행한다.
2. 출력은 길게 붙이지 말고 핵심만 요약해 보고한다. 파일이 생성됐다면 경로를 알린다.
3. 출력에 `[agy 없음]`이 나오면 Antigravity CLI가 설치되지 않은 PC다. 설치는 사용자가 직접 해야 한다고 안내한다.
4. 출력에 `[인증 필요]`가 나오면 사용자에게 터미널에서 `agy login`을 직접 실행하라고 안내한다(로그인은 사용자가 직접).
5. 기밀·개인정보·고객 데이터는 Gemini로 보내지 않는다. Gemini 결과는 초안으로 취급하고 사실은 별도 검증한다.

## 한계
- `agy`(Antigravity CLI)가 설치·로그인된 PC에서만 동작한다.
- Gemini가 파일을 수정하는 도구를 쓸 수 있으므로, 읽기 전용 질의 위주로 사용한다.
