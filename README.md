# 텍스트 키워드 추출 및 이미지 생성 프로젝트

Gemini API를 사용하여 텍스트에서 핵심 키워드를 추출하고, 해당 키워드를 기반으로 고품질 이미지를 생성하는 프로젝트입니다.

## 사용 모델

- **키워드 추출**: Gemini 2.5 Flash (`gemini-2.5-flash`)
- **이미지 생성**: Gemini 2.5 Flash Image (`gemini-2.5-flash-image`)

## 기능

1. **키워드 추출**: Gemini 2.5 Flash를 사용하여 텍스트에서 핵심 키워드를 자동으로 추출
2. **고품질 프롬프트 생성**: 추출된 키워드를 기반으로 이미지 생성에 최적화된 상세 프롬프트 생성
3. **실제 이미지 생성**: gemini-2.5-flash-image 모델로 PNG 이미지 파일 생성
4. **🎨 브랜드 가이드라인 통합**: Anthropic 브랜드 색상 팔레트 자동 적용
   - Dark (#141413), Light (#faf9f5)
   - Accent colors: Orange (#d97757), Blue (#6a9bcc), Green (#788c5d)
5. **✨ 디자인 원칙**: 단순하고 깔끔한 아이콘/일러스트 스타일
   - 미니멀리즘과 플랫 디자인 미학
   - 깔끔한 라인과 명확한 형태
   - 충분한 여백과 정돈된 구성
   - 의도적이고 제한된 색상 팔레트

## 설치 방법

### 1. 패키지 설치

```bash
pip install -r requirements.txt
```

### 2. API 키 설정

Google AI Studio에서 API 키를 발급받습니다:
- https://aistudio.google.com/app/apikey

`.env` 파일을 생성하고 API 키를 설정합니다:

```bash
cp .env.example .env
```

`.env` 파일을 열어 API 키를 입력:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

## 사용 방법

```bash
# 대화형 모드
python main.py

# 파일 입력
python main.py sample_text.txt
```

## 프로젝트 구조

```
.
├── main.py                     # 메인 애플리케이션
├── keyword_extractor.py        # 키워드 추출 모듈 (Gemini 2.5 Flash)
├── image_generator.py          # 이미지 생성 모듈 (gemini-2.5-flash-image)
├── requirements.txt            # 패키지 요구사항
├── README.md                   # 프로젝트 문서
├── .env.example               # 환경 변수 예시
├── .env                       # 환경 변수 (직접 생성)
├── sample_text.txt            # 샘플 텍스트
└── output/                    # 생성된 이미지 저장 폴더
```

## 예시

### 입력 텍스트

```
Steam에서 리눅스 게이머 점유율 3% 돌파

2025년 10월 Steam 하드웨어 & 소프트웨어 설문조사에서 리눅스 게이머 점유율이
3.05%를 기록하며 사상 처음으로 3%를 넘어섰습니다.
```

### 추출되는 키워드 (예시)

- Steam Deck
- 리눅스
- 게임
- SteamOS Holo
- Arch Linux

### 생성 결과

실제 PNG 이미지 파일 생성: `output/generated_gemini_20251103_141234.png`

## 디자인 원칙

이 프로젝트는 Anthropic의 브랜드 가이드라인을 활용하여 단순하고 깔끔한 아이콘/일러스트 스타일의 이미지를 생성합니다.

### 브랜드 색상 팔레트

```python
BRAND_COLORS = {
    'dark': '#141413',        # 주 텍스트 및 배경
    'light': '#faf9f5',       # 밝은 배경
    'mid_gray': '#b0aea5',    # 보조 요소
    'light_gray': '#e8e6dc',  # 보조 요소
    'orange': '#d97757',      # 악센트
    'blue': '#6a9bcc',        # 악센트
    'green': '#788c5d'        # 악센트
}
```

### 디자인 철학

1. **미니멀리즘**: 단순하고 깔끔한 아이콘/일러스트 스타일
2. **플랫 디자인**: 깔끔한 라인과 명확한 형태, 복잡한 디테일 없음
3. **여백 활용**: 충분한 화이트 스페이스로 정돈된 느낌
4. **직관적 이해**: 한눈에 알아볼 수 있는 전문적이고 모던한 디자인

### 디자인 원칙 제어

```python
from image_generator import ImageGenerator

# 디자인 원칙 적용 (기본값)
generator = ImageGenerator(use_design_principles=True)

# 디자인 원칙 비적용
generator = ImageGenerator(use_design_principles=False)
```

## 주의사항

- Gemini API는 사용량에 따라 요금이 부과될 수 있습니다 (무료 할당량 있음)
- 이미지 생성에는 약 10-30초가 소요됩니다
- API 사용 제한이 있을 수 있으니 Google AI Studio의 할당량을 확인하세요

## 라이선스

MIT License

## 기여

이슈 및 풀 리퀘스트는 언제나 환영합니다!
