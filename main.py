"""
텍스트에서 키워드를 추출하고 이미지를 생성하는 메인 애플리케이션
"""
import os
import sys
from dotenv import load_dotenv
from keyword_extractor import KeywordExtractor
from image_generator import ImageGenerator


def main():
    # 환경 변수 로드
    load_dotenv()

    # API 키 확인
    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("오류: GOOGLE_API_KEY가 설정되지 않았습니다.")
        print(".env 파일을 생성하고 API 키를 설정해주세요.")
        print("예시: GOOGLE_API_KEY=your_api_key_here")
        return

    print("=" * 60)
    print("텍스트 기반 키워드 추출 및 이미지 생성 프로젝트")
    print("=" * 60)
    print()

    # 텍스트 입력
    print("분석할 텍스트를 입력해주세요 (여러 줄 입력 가능, 입력 종료: 빈 줄 입력):")
    print("-" * 60)

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    text = "\n".join(lines)

    if not text.strip():
        print("텍스트가 입력되지 않았습니다.")
        return

    print()
    print("=" * 60)

    try:
        # 키워드 추출
        print("1. 키워드 추출 중...")
        extractor = KeywordExtractor(api_key)
        keywords = extractor.extract_keywords(text, num_keywords=5)

        print(f"\n추출된 키워드: {', '.join(keywords)}")
        print()

        # 이미지 프롬프트 생성
        print("2. 이미지 생성 프롬프트 생성 중...")
        image_prompt = extractor.create_image_prompt(keywords)
        print(f"\n생성된 프롬프트:\n{image_prompt}")
        print()

        # 이미지 생성
        print("3. 이미지 생성 중...")
        generator = ImageGenerator(api_key)
        output_path = generator.generate_image(image_prompt)

        if output_path:
            print()
            print("=" * 60)
            print(f"✓ 완료! 이미지가 생성되었습니다: {output_path}")
            print("=" * 60)
        else:
            print()
            print("=" * 60)
            print("이미지 생성에 실패했습니다.")
            print("=" * 60)

    except Exception as e:
        print(f"\n오류 발생: {e}")
        import traceback
        traceback.print_exc()


def main_with_file(file_path: str):
    """
    파일에서 텍스트를 읽어 처리합니다.

    Args:
        file_path: 텍스트 파일 경로
    """
    load_dotenv()

    api_key = os.getenv("GOOGLE_API_KEY")
    if not api_key:
        print("오류: GOOGLE_API_KEY가 설정되지 않았습니다.")
        return

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read()

        print(f"파일에서 텍스트를 읽었습니다: {file_path}")
        print("=" * 60)

        # 키워드 추출
        print("1. 키워드 추출 중...")
        extractor = KeywordExtractor(api_key)
        keywords = extractor.extract_keywords(text, num_keywords=5)

        print(f"\n추출된 키워드: {', '.join(keywords)}")
        print()

        # 이미지 프롬프트 생성
        print("2. 이미지 생성 프롬프트 생성 중...")
        image_prompt = extractor.create_image_prompt(keywords)
        print(f"\n생성된 프롬프트:\n{image_prompt}")
        print()

        # 이미지 생성
        print("3. 이미지 생성 중...")
        generator = ImageGenerator(api_key)
        output_path = generator.generate_image(image_prompt)

        if output_path:
            print()
            print("=" * 60)
            print(f"✓ 완료! 이미지가 생성되었습니다: {output_path}")
            print("=" * 60)

    except FileNotFoundError:
        print(f"오류: 파일을 찾을 수 없습니다 - {file_path}")
    except Exception as e:
        print(f"\n오류 발생: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        # 파일 경로가 인자로 주어진 경우
        main_with_file(sys.argv[1])
    else:
        # 대화형 모드
        main()
