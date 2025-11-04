"""
Gemini 이미지 생성 모듈
브랜드 가이드라인 및 캔버스 디자인 원칙 통합
"""
import os
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
from datetime import datetime


class ImageGenerator:
    # Anthropic Brand Guidelines 색상 팔레트
    BRAND_COLORS = {
        'dark': '#141413',
        'light': '#faf9f5',
        'mid_gray': '#b0aea5',
        'light_gray': '#e8e6dc',
        'orange': '#d97757',
        'blue': '#6a9bcc',
        'green': '#788c5d'
    }

    # Design 원칙
    DESIGN_PRINCIPLES = {
        'style': 'Simple, clean icon or illustration style',
        'aesthetic': 'Minimalist and flat design',
        'composition': 'Limited intentional color palette, generous white space, clear hierarchy',
        'clarity': 'Professional, modern, and easy to understand at a glance'
    }

    def __init__(self, api_key: str = None, use_design_principles: bool = True):
        """
        Gemini API를 초기화합니다.

        Args:
            api_key: Google API 키. 없으면 환경변수에서 읽습니다.
            use_design_principles: 디자인 원칙을 프롬프트에 적용할지 여부 (기본값: True)
        """
        self.api_key = api_key or os.getenv("GOOGLE_API_KEY")
        if not self.api_key:
            raise ValueError("GOOGLE_API_KEY가 설정되지 않았습니다.")

        self.use_design_principles = use_design_principles

        # google-genai SDK 클라이언트 초기화
        self.client = genai.Client(api_key=self.api_key)
        self.model_name = "gemini-2.5-flash-image"

    def enhance_prompt_with_design_principles(self, base_prompt: str) -> str:
        """
        브랜드 가이드라인과 캔버스 디자인 원칙을 적용하여 프롬프트를 강화합니다.

        Args:
            base_prompt: 기본 프롬프트

        Returns:
            강화된 프롬프트
        """
        if not self.use_design_principles:
            return base_prompt

        # 색상 팔레트 설명
        color_palette = f"Use a limited, intentional color palette inspired by: dark ({self.BRAND_COLORS['dark']}), light ({self.BRAND_COLORS['light']}), accents of orange ({self.BRAND_COLORS['orange']}), blue ({self.BRAND_COLORS['blue']}), and green ({self.BRAND_COLORS['green']})."

        # 디자인 원칙 적용
        enhanced_prompt = f"""{base_prompt}

Style and Quality Guidelines:
- Simple, clean icon or illustration style
- Minimalist and flat design aesthetic
- Clean lines and clear, recognizable shapes
- {color_palette}
- Generous white space and breathing room
- No complex details or textures
- Professional, modern, and easy to understand at a glance"""

        return enhanced_prompt

    def get_color_palette_info(self) -> str:
        """
        브랜드 색상 팔레트 정보를 반환합니다.

        Returns:
            색상 팔레트 정보 문자열
        """
        info = "Anthropic Brand Color Palette:\n"
        for name, hex_code in self.BRAND_COLORS.items():
            info += f"  - {name.replace('_', ' ').title()}: {hex_code}\n"
        return info

    def generate_image(self, prompt: str, output_dir: str = "output", aspect_ratio: str = "1:1") -> str:
        """
        프롬프트를 기반으로 이미지를 생성합니다.

        Args:
            prompt: 이미지 생성 프롬프트
            output_dir: 이미지 저장 디렉토리
            aspect_ratio: 이미지 비율 (예: "1:1", "16:9", "9:16", "4:3", "3:4")

        Returns:
            생성된 이미지 파일 경로
        """
        try:
            # 출력 디렉토리 생성
            os.makedirs(output_dir, exist_ok=True)

            # 디자인 원칙 적용
            enhanced_prompt = self.enhance_prompt_with_design_principles(prompt)

            print(f"\n이미지 생성 중...")
            print(f"모델: {self.model_name}")
            print(f"기본 프롬프트: {prompt[:100]}..." if len(prompt) > 100 else f"기본 프롬프트: {prompt}")
            if self.use_design_principles:
                print("✓ 디자인 원칙 적용됨 (브랜드 가이드라인 + 캔버스 디자인)")

            # Gemini 2.5 Flash Image로 이미지 생성
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[enhanced_prompt],
                config=types.GenerateContentConfig(
                    image_config=types.ImageConfig(
                        aspect_ratio=aspect_ratio,
                    )
                )
            )

            # 응답에서 이미지 추출
            image = None
            for part in response.candidates[0].content.parts:
                if part.text is not None:
                    print(f"\n생성된 텍스트 설명: {part.text[:200]}...")
                elif part.inline_data is not None:
                    image = Image.open(BytesIO(part.inline_data.data))
                    break

            if image is None:
                print("\n❌ 이미지 생성 실패: 응답에 이미지가 없습니다.")
                return None

            # 이미지 저장
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"generated_gemini_{timestamp}.png"
            filepath = os.path.join(output_dir, filename)

            image.save(filepath)

            print(f"\n✓ 이미지 생성 완료: {filepath}")
            print(f"  크기: {image.size[0]}x{image.size[1]}")
            print(f"  비율: {aspect_ratio}")

            return filepath

        except Exception as e:
            print(f"\n❌ 이미지 생성 중 오류 발생: {e}")
            print(f"오류 타입: {type(e).__name__}")
            import traceback
            traceback.print_exc()
            return None

    def generate_from_keywords(self, keywords: list, output_dir: str = "output", aspect_ratio: str = "1:1") -> str:
        """
        키워드 리스트로부터 직접 이미지를 생성합니다.

        Args:
            keywords: 키워드 리스트
            output_dir: 이미지 저장 디렉토리
            aspect_ratio: 이미지 비율

        Returns:
            생성된 이미지 파일 경로
        """
        prompt = ", ".join(keywords)
        return self.generate_image(prompt, output_dir, aspect_ratio)
