# muse-wrapped

내 인스타 2026년 연말결산 카드를 뮤즈(Muse)에서 뽑는 도구입니다.

![스토리 카드 예시](example/story.png)

## 쓰는 법
1. 뮤즈에 내 인스타 계정을 연결합니다.
2. 요청문을 복사해 뮤즈에 붙여 넣습니다.
3. 뮤즈가 이 저장소에서 파일을 받아도 되는지 물으면 허용합니다.

숫자는 뮤즈가 조회하고, 그림은 `wrapped.py`가 그립니다. 그래서 누가 뽑아도 디자인이 같습니다.

## 나오는 카드
| 파일 | 내용 | 필요한 기록 |
|---|---|---|
| wrapped_1 | 결산 카드 | 별명과 숫자 하나 이상 |
| wrapped_2 | 올해의 최애 입장권 | 좋아요 |
| wrapped_3 | 내 인스타 별명 | 별명 |
| wrapped_4 | 올린 글. 올린 글이 없으면 관심 주제 | 글 또는 저장, 좋아요 |
| wrapped_5 | 올린 스토리 | 스토리 |
| wrapped_6 | 혼자 있을 때와 남들 앞의 나 | 저장과 스토리 |
| wrapped_7 | 세로 스토리용(1080x1920) | 별명과 숫자 하나 이상 |

기록이 없는 카드는 건너뜁니다.

## 개인정보
- `wrapped.py`는 인터넷에 접속하지 않습니다. 받은 숫자로 그림만 그립니다.
- 카드에 다른 사람 계정 이름을 가리려면 `data.json`의 `계정가리기`를, 사진을 흐리게 하려면 `사진흐림`을 `true`로 바꿉니다.

## 직접 실행하기
```
pip install pillow
python3 wrapped.py data.json 저장폴더
```

## 글꼴
Pretendard를 SIL Open Font License 1.1에 따라 함께 넣었습니다. 전문은 `licenses`에 있습니다.

큰 글자에 다른 글꼴을 쓰려면 글꼴 파일을 `fonts/head.ttf`로 저장합니다. 카드 원본은 [Do Hyeon](https://github.com/google/fonts/tree/main/ofl/dohyeon)을 씁니다. 파일이 없으면 Pretendard로 그립니다.
