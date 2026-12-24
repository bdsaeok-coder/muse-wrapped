# muse-wrapped

내 인스타 2026년을 스토리에 올릴 카드로 뽑는 도구입니다. 메타의 에이전트 뮤즈(Muse)에서 씁니다.

<p><img src="example/story_1.png" width="24%"> <img src="example/story_2.png" width="24%"> <img src="example/story_3.png" width="24%"> <img src="example/story_4.png" width="24%"></p>
<p><img src="example/story_5.png" width="24%"> <img src="example/story_6.png" width="24%"> <img src="example/story_7.png" width="24%"></p>

에디터 기록으로 그린 예시입니다. 다른 사람 계정은 가리고 사진은 뺐습니다.

## 쓰는 법
1. 뮤즈에 내 인스타 계정을 연결합니다.
2. [프롬프트](prompt.txt)를 복사해 뮤즈에 붙여 넣습니다.
3. 뮤즈가 파일을 받아도 되는지 물으면 허용합니다.
4. 마음에 드는 카드를 저장해 스토리에 올립니다.

숫자는 뮤즈가 조회하고, 그림은 `wrapped.py`가 그립니다. 그래서 누가 뽑아도 디자인이 같습니다.

## 나오는 카드
| 파일 | 내용 | 필요한 기록 |
|---|---|---|
| story_1 | 한 장으로 보는 결산 | 별명과 숫자 하나 이상 |
| story_2 | 올해의 최애 입장권 | 좋아요나 저장 |
| story_3 | 내 인스타 별명과 눈팅 등급 | 별명. 등급은 좋아요, 글, 스토리를 모두 셌을 때 |
| story_4 | 내 글에 하트를 제일 많이 눌러 준 단골 | 올린 글 |
| story_5 | 가장 바빴던 달과 제일 사랑받은 글 | 올린 글 |
| story_6 | 올린 스토리와 가장 많이 본 스토리 | 스토리. 조회수는 프로페셔널 계정에서만 나옵니다 |
| story_7 | 혼자 있을 때와 남들 앞의 나 | 저장과 스토리 |

모두 1080x1920입니다. 글자는 인스타 화면의 단추에 가리지 않는 자리에 있습니다. 기록이 없는 카드는 건너뜁니다.

올린 글과 스토리가 없어도 좋아요와 저장이 있으면 아래 3장이 나옵니다. 에디터 기록에서 올린 글과 스토리를 빼고 그린 예시입니다.

<p><img src="example/no_posts_1.png" width="24%"> <img src="example/no_posts_2.png" width="24%"> <img src="example/no_posts_3.png" width="24%"></p>

카드 맨 아래에 작게 들어가는 `@ai.trend.kr`은 이 도구를 만든 곳입니다. 빼고 싶으면 `data.json`의 `만든곳`을 `""`로 바꾸거나, 뮤즈에게 "카드 아래 계정 이름을 빼고 다시 뽑아 줘"라고 말하면 됩니다.

1, 2, 4번은 다른 사람 계정을 가린 `_hide` 판이 함께 나옵니다. 친구 이름이 보이는 카드는 올리기 전에 친구에게 먼저 물어봐 주세요.

## 눈팅 등급
올해 누른 하트 수를 올린 글과 스토리 수로 나눕니다. 1보다 작으면 수다쟁이, 1부터 맞장구 장인, 5부터 눈팅러, 20부터 눈팅 고수, 100부터 눈팅의 신입니다. 올린 것이 없으면 눈팅의 신입니다. 재미로 보는 등급이고 기준은 에디터가 정했습니다. 셋 중 하나라도 못 세면 등급 없이 별명만 나옵니다.

`data.json`에서 `null`은 못 센 것, `0` 열두 개는 하나도 안 올린 것입니다.

## 다시 뽑기
한 번 조회한 뒤에는 뮤즈에 이어서 말하면 됩니다.
- "별명을 두 번째 후보로 바꿔서 다시 뽑아 줘"
- "최애와 단골에서 @계정이름 을 빼고 다시 뽑아 줘"
- "올린 글 카드에서 사진을 빼 줘"

## 개인정보
`wrapped.py`는 인터넷에 접속하지 않습니다. 받은 숫자와 사진으로 그림만 그립니다.

## 직접 실행하기
```
pip install pillow
python3 wrapped.py data.json 저장폴더
python3 wrapped.py data.json 저장폴더 가로
```
끝에 `가로`를 붙이면 1080x764 카드가 나옵니다.

## 글꼴
Pretendard를 SIL Open Font License 1.1에 따라 함께 넣었습니다. 전문은 `licenses`에 있습니다.

큰 글자에는 [Do Hyeon](https://github.com/google/fonts/tree/main/ofl/dohyeon)을 씁니다. 글꼴 파일을 `fonts/head.ttf`로 저장하면 되고, 없으면 Pretendard로 그립니다.
