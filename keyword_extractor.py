"""
Gemini 2.5 Flash를 사용한 키워드 추출 모듈
"""
import os
from google import genai
from google.genai import types
from typing import List


class KeywordExtractor:
    def __init__(self, api_key: str = None):
        """
        Gemini API를 초기화합니다.

        Args:
            api_key: Google API 키. 없으면 환경변수에서 읽습니다.
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY가 설정되지 않았습니다.")

        # google-genai SDK 클라이언트 초기화
        self.client = genai.Client(api_key=self.api_key)
        self.model_name = 'gemini-2.5-flash'

    def extract_keywords(self, text: str, num_keywords: int = 5) -> List[str]:
        """
        텍스트에서 핵심 키워드를 추출합니다.

        Args:
            text: 분석할 텍스트
            num_keywords: 추출할 키워드 개수

        Returns:
            추출된 키워드 리스트
        """
        prompt = f"""
다음 텍스트의 핵심 키워드를 {num_keywords}개 추출해주세요.
이미지 생성에 사용될 키워드이므로, 시각적으로 표현 가능한 구체적인 명사나 형용사를 선택해주세요.

텍스트:
{text}

키워드만 쉼표로 구분하여 출력해주세요. 다른 설명은 필요없습니다.
"""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[prompt]
            )
            keywords_text = response.text.strip()

            # 쉼표로 구분된 키워드를 리스트로 변환
            keywords = [kw.strip() for kw in keywords_text.split(',')]

            return keywords[:num_keywords]

        except Exception as e:
            print(f"키워드 추출 중 오류 발생: {e}")
            import traceback
            traceback.print_exc()
            return []

    def create_image_prompt(self, keywords: List[str], visual_focused: bool = True) -> str:
        """
        키워드로부터 이미지 생성을 위한 프롬프트를 생성합니다.

        Args:
            keywords: 키워드 리스트
            visual_focused: 비주얼 중심의 고품질 프롬프트 생성 여부 (기본값: True)

        Returns:
            이미지 생성용 프롬프트
        """
        keywords_str = ", ".join(keywords)

        if visual_focused:
            prompt = f"""
다음 키워드들을 기반으로 단순하고 깔끔한 아이콘/일러스트 스타일의 이미지를 설명하는 프롬프트를 영어로 작성해주세요:
{keywords_str}

중요한 지침:
1. 단순하고 미니멀한 디자인으로 구성하세요
2. 아이콘이나 심플한 일러스트레이션 스타일을 사용하세요
3. 깔끔한 라인과 명확한 형태를 강조하세요
4. 플랫 디자인 또는 단순한 2D 스타일로 표현하세요
5. 제한적이고 조화로운 색상 팔레트를 사용하세요 (예: 어두운 톤, 밝은 톤, 오렌지/블루/그린 악센트)
6. 복잡한 디테일보다는 심플하고 직관적인 형태를 우선하세요
7. 여백을 충분히 활용하여 깨끗하고 정돈된 느낌을 주세요

키워드 나열이 아닌 서술적인 문단으로 작성하세요.
프롬프트만 출력하고 다른 설명은 하지 마세요.
"""
        else:
            prompt = f"""
다음 키워드들을 기반으로 하나의 일관된 이미지를 설명하는 프롬프트를 영어로 작성해주세요:
{keywords_str}

구체적이고 시각적인 서술적 단락으로 작성해주세요.
프롬프트만 출력하고 다른 설명은 하지 마세요.
"""

        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[prompt]
            )
            return response.text.strip()

        except Exception as e:
            print(f"프롬프트 생성 중 오류 발생: {e}")
            import traceback
            traceback.print_exc()
            return keywords_str
