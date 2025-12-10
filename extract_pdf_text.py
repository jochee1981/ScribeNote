"""
PDF 텍스트 추출 프로그램
repository/pdfs 폴더에 있는 모든 PDF 파일에서 텍스트를 추출합니다.
"""

import os
from pathlib import Path
from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    """PDF 파일에서 텍스트를 추출합니다."""
    try:
        reader = PdfReader(pdf_path)
        text = ""
        
        print(f"처리 중: {os.path.basename(pdf_path)} ({len(reader.pages)} 페이지)")
        
        for page_num, page in enumerate(reader.pages, start=1):
            page_text = page.extract_text()
            text += f"\n--- 페이지 {page_num} ---\n"
            text += page_text
            text += "\n"
        
        return text
    except Exception as e:
        print(f"오류 발생 ({pdf_path}): {str(e)}")
        return None


def main():
    # PDF 폴더 경로
    pdf_folder = Path("repository/pdfs")
    output_folder = Path("repository/extracted_texts")
    
    # 출력 폴더가 없으면 생성
    output_folder.mkdir(parents=True, exist_ok=True)
    
    # PDF 파일 목록 가져오기
    pdf_files = list(pdf_folder.glob("*.pdf"))
    
    if not pdf_files:
        print(f"PDF 파일을 찾을 수 없습니다: {pdf_folder}")
        return
    
    print(f"총 {len(pdf_files)}개의 PDF 파일을 찾았습니다.\n")
    
    # 각 PDF 파일 처리
    for pdf_file in pdf_files:
        print(f"\n{'='*60}")
        print(f"파일: {pdf_file.name}")
        print(f"{'='*60}")
        
        # 텍스트 추출
        extracted_text = extract_text_from_pdf(pdf_file)
        
        if extracted_text:
            # 출력 파일 경로 (PDF 이름과 동일하지만 .txt 확장자)
            output_file = output_folder / f"{pdf_file.stem}.txt"
            
            # 텍스트 파일로 저장
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(f"원본 파일: {pdf_file.name}\n")
                f.write(f"{'='*60}\n\n")
                f.write(extracted_text)
            
            print(f"✓ 텍스트 추출 완료: {output_file}")
            print(f"  추출된 텍스트 길이: {len(extracted_text)} 문자")
        else:
            print(f"✗ 텍스트 추출 실패: {pdf_file.name}")
    
    print(f"\n{'='*60}")
    print(f"모든 작업이 완료되었습니다!")
    print(f"추출된 텍스트 파일 위치: {output_folder}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()

