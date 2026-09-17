# 토큰(Token)이란 무엇인가 — AI는 글자가 아니라 "조각"으로 문장을 읽는다

카테고리: AI | 플랫폼: 티스토리 | 시리즈: 티스토리(AI) 1년 로드맵 — W1 Day3(2편 중 1편, 주간 프로젝트 1일차)
난이도: 초보 | 상태: 초안(발행 승인 전)

---

혹시 ChatGPT나 Claude 요금제에서 "토큰"이라는 말을 보고 "그게 글자 수 얘기하는 건가?" 하고 대충 넘어간 적 있으세요? 결론부터 말하면 토큰은 글자 수와 비슷하지만 완전히 같지는 않아요. 지난 두 편에서 LLM이 뭔지, 전통적인 AI와 뭐가 다른지 살펴봤는데요, 오늘부터는 이번 주 내내 만들어볼 작은 프로젝트, "토큰 계산기"의 첫걸음을 시작해볼게요. AI가 우리 글을 어떻게 "읽는지" 그 최소 단위부터 짚고 넘어갈 거예요.

## 이 글에서 배울 내용

- 토큰(Token)이 정확히 뭘 가리키는 단어인지
- AI가 왜 글자 하나하나가 아니라 "토큰" 단위로 글을 처리하는지
- 파이썬 `tiktoken` 라이브러리로 텍스트의 토큰 수를 직접 세어보는 스크립트 작성

## 토큰(Token)이란 무엇인가

토큰은 AI가 텍스트를 처리할 때 사용하는 최소 단위예요. 우리가 문장을 읽을 때는 "글자" 또는 "단어" 단위로 인식하지만, LLM은 그보다 조금 다른 방식으로 문장을 잘게 쪼개서 처리해요. 이 쪼개진 조각 하나하나가 토큰이에요.

비유하자면 토큰은 레고 블록 같은 거예요. 완성된 레고 작품(문장)을 보면 하나로 이어진 것처럼 보이지만, 사실은 여러 개의 블록(토큰)이 조립된 결과예요. 다만 레고 블록은 크기가 일정한데, 토큰은 크기가 자주 달라져요. 어떤 토큰은 단어 하나 전체이고, 어떤 토큰은 단어의 일부분일 수도 있어요.

## AI는 왜 글자가 아니라 토큰 단위로 읽을까

AI가 굳이 글자 하나하나 대신 토큰이라는 조금 더 큰 단위를 쓰는 이유는 효율성 때문이에요. 만약 알파벳 한 글자씩 처리한다면, 자주 나오는 단어("the", "is" 같은)조차 매번 여러 글자를 하나하나 조합해야 해서 비효율적이에요. 반대로 단어 전체를 하나의 단위로만 쓰면, 처음 보는 단어나 오타가 났을 때 아예 처리할 방법이 없어져요.

그래서 LLM은 그 중간 지점을 택했어요. 자주 나오는 단어나 조각은 통째로 하나의 토큰으로 묶고, 잘 안 나오는 단어는 더 작은 조각(심하면 알파벳 단위)으로 쪼개는 방식이에요. 이런 방식을 BPE(Byte Pair Encoding)라고 부르는데, 지금 단계에서는 이름까지 외우실 필요는 없고 "자주 쓰는 조각은 크게, 낯선 조각은 작게 자른다" 정도로 이해하시면 충분해요.

## 왜 "토큰 수"가 중요할까

ChatGPT·Claude 같은 서비스의 요금제나 한 번에 주고받을 수 있는 글의 최대 길이는 모두 글자 수가 아니라 토큰 수로 계산돼요. 그래서 "이 문서를 AI에 넣을 수 있을까?"를 가늠하려면, 글자 수가 아니라 토큰 수를 기준으로 생각하는 습관이 필요해요. 이번 주 내내 만들 토큰 계산기 프로젝트가 바로 이 감을 잡기 위한 도구예요.

## 직접 만들어보는 실습 — tiktoken으로 토큰 수 세어보기

이제 이번 주 프로젝트의 첫 스크립트를 만들어볼게요. OpenAI가 공개한 `tiktoken`이라는 파이썬 라이브러리를 쓸 건데, 이 라이브러리는 GPT 계열 모델이 실제로 쓰는 것과 같은 방식으로 텍스트를 토큰으로 쪼개줘요.

① 터미널을 열고 `pip install tiktoken` 명령으로 라이브러리를 설치해요.

② `token_counter.py` 파일을 만들고, 아래 코드를 작성해요.

```python
import argparse
import sys
import tiktoken

sys.stdout.reconfigure(encoding="utf-8")


def count_tokens(text: str, encoding_name: str = "cl100k_base"):
    encoding = tiktoken.get_encoding(encoding_name)
    token_ids = encoding.encode(text)
    pieces = [encoding.decode([tid]) for tid in token_ids]
    return len(token_ids), pieces


def main():
    parser = argparse.ArgumentParser(description="Count tokens in a text string.")
    parser.add_argument("text", help="Text to tokenize")
    parser.add_argument("--encoding", default="cl100k_base")
    args = parser.parse_args()

    count, pieces = count_tokens(args.text, args.encoding)
    print(f"Encoding: {args.encoding}")
    print(f"Character count: {len(args.text)}")
    print(f"Token count: {count}")
    print(f"Token pieces: {pieces}")


if __name__ == "__main__":
    main()
```

③ 터미널에서 아래처럼 실행해요.

```bash
python token_counter.py "Hello, how are you today?"
```

④ 실제로 실행하면 이런 결과가 나와요.

```text
Encoding: cl100k_base
Character count: 25
Token count: 7
Token pieces: ['Hello', ',', ' how', ' are', ' you', ' today', '?']
```

⑤ 결과를 보면 25글자짜리 문장이 7개의 토큰으로 쪼개졌어요. "Hello"는 통째로 하나의 토큰이 됐고, 쉼표(,)와 물음표(?)도 각각 독립된 토큰이 됐어요. "how", " are", " you", " today"처럼 단어 앞에 공백이 붙은 채로 하나의 토큰이 되는 것도 눈여겨보시면 좋아요 — 공백이 다음 단어와 한 세트로 묶인다는 걸 확인할 수 있어요.

**실행 확인 범위**: 이 실습은 영어 문장 하나를 실제로 tiktoken 라이브러리로 실행해서 나온 결과예요. 한글 문장을 넣었을 때는 결과가 상당히 다르게 나오는데(글자 수와 토큰 수가 거의 같아지는 등), 이 비교는 내일 2편에서 실제 실행 결과와 함께 자세히 다뤄요.

## Q&A

**Q1. `tiktoken`은 어떤 모델에서 쓰는 토큰 계산 방식인가요?**
`tiktoken`은 OpenAI가 GPT 계열 모델(GPT-3.5, GPT-4 등)을 위해 공개한 토큰화 라이브러리예요. 오늘 실습에서 쓴 `cl100k_base`는 GPT-3.5·GPT-4 계열이 사용하는 인코딩 이름이에요. 다만 Claude나 Gemini는 각자 다른 토큰화 방식을 쓰기 때문에, 같은 문장이라도 서비스마다 토큰 수가 조금씩 다르게 나올 수 있어요. 그래서 오늘 세어본 숫자는 "GPT 계열 기준"이라는 걸 기억해두시면, 나중에 다른 서비스의 토큰 수와 비교할 때 혼동하지 않으실 거예요.

**Q2. 토큰 수와 글자 수, 실제로 얼마나 차이 나나요?**
오늘 실습에서 쓴 영어 문장 "Hello, how are you today?"는 25글자인데 토큰은 7개였어요. 대략 3.5글자당 토큰 1개꼴이었죠. 영어는 이렇게 자주 쓰는 단어가 통째로 토큰 하나가 되는 경우가 많아서 글자 수보다 토큰 수가 훨씬 적게 나오는 편이에요. 다만 이 비율이 모든 언어에서 똑같지는 않은데, 특히 한글은 사정이 많이 달라요. 이 차이는 정확히 다음 편(Day3-2편)에서 실제로 같은 스크립트에 한글 문장을 넣어본 결과로 비교해볼 예정이에요.

**Q3. 스크립트를 실행했는데 "ModuleNotFoundError: No module named 'tiktoken'"이라고 나와요.**
이건 ①단계의 설치 명령이 아직 실행되지 않았거나, 설치는 됐지만 다른 파이썬 환경에서 스크립트를 실행하고 있을 때 흔히 나는 에러예요. 먼저 터미널에서 `pip install tiktoken`을 다시 실행해서 설치가 잘 됐는지 확인해보세요. 그래도 같은 에러가 나면, 컴퓨터에 파이썬이 여러 버전 설치돼 있어서 설치한 환경과 실행하는 환경이 다를 수 있어요. 이럴 땐 `pip install tiktoken`을 실행할 때 쓴 것과 같은 `python` 명령으로 스크립트를 실행하고 있는지 확인해보시면 대부분 해결돼요.

## 정리

오늘은 토큰이 정확히 뭔지, 그리고 왜 AI가 글자 대신 토큰 단위로 텍스트를 처리하는지 살펴봤어요.

- 토큰은 AI가 텍스트를 처리하는 최소 단위이고, 단어 전체일 수도 단어의 일부일 수도 있다.
- 자주 쓰는 조각은 크게, 낯선 조각은 작게 자르는 방식(BPE)으로 효율성을 맞춘다.
- 요금제·컨텍스트 길이는 모두 글자 수가 아니라 토큰 수 기준이라, `tiktoken`으로 직접 세어보는 습관이 도움이 된다.

오늘 만든 스크립트가 이번 주 프로젝트의 첫 조각이에요. 실습해보다가 에러가 나거나 결과가 예상과 다르면 댓글로 남겨주세요. 이 글이 도움이 됐다면 북마크해두세요! 다음 글에서는 오늘 만든 스크립트로 한글 문장을 직접 넣어보면서, 영어와 한글의 토큰화가 얼마나 다른지 실제 숫자로 비교해볼게요.

---

이 글은 `docs/content-calendar-tistory-ai.md`의 W1 Day3-1편 계획과 `phi-worker/blog_generator_app/tone_guide.py`의 티스토리 어투·구조 규칙(서론/본문1/본문2 실습/Q&A/결론)에 맞춰 작성한 초안입니다. 본문2의 실행 결과는 실제로 `pip install tiktoken` 설치 후 스크립트를 실행해 확인한 값입니다. 실제 발행은 사람 승인 후 진행합니다. 스크립트 사본: `docs/tistory-ai-posts/week01-token-counter/token_counter.py`
