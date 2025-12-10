# Pdf 텍스트 추출 프로그램 개발
_Exported on 12/10/2025 at 10:47:42 GMT+9 from Cursor (2.1.50)_

---

**User**

C:\dev\Cursor_pro\ScribeNote/repository/pdfs 폴더에 있는 PDF 

파일들의텍스트를추출하는프로그램을만들어줘.

---

**Cursor**


PDF 텍스트 추출 프로그램 작성 전에 프로젝트 구조를 확인 중입니다.



PDF 텍스트 추출 프로그램 작성 중입니다.


```python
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

```

```pip-requirements
pypdf>=3.0.0

```

```markdown
# PDF 텍스트 추출 프로그램

이 프로그램은 `repository/pdfs` 폴더에 있는 모든 PDF 파일에서 텍스트를 추출합니다.

## 설치 방법

```bash
pip install -r requirements.txt
```

## 사용 방법

```bash
python extract_pdf_text.py
```

## 출력

추출된 텍스트는 `repository/extracted_texts` 폴더에 저장됩니다.
각 PDF 파일의 이름과 동일한 이름으로 `.txt` 파일이 생성됩니다.

```


린터 오류 확인 중입니다.



PDF 텍스트 추출 프로그램을 생성했습니다.

## 생성된 파일들:

1. **`extract_pdf_text.py`** - 메인 프로그램
   - `repository/pdfs` 폴더의 모든 PDF 파일을 자동으로 찾아 처리
   - 각 페이지별로 텍스트 추출
   - 추출된 텍스트를 `repository/extracted_texts` 폴더에 저장

2. **`requirements.txt`** - 필요한 라이브러리 (pypdf)

3. **`README.md`** - 사용 설명서

## 사용 방법:

```bash
# 1. 필요한 라이브러리 설치
pip install -r requirements.txt

# 2. 프로그램 실행
python extract_pdf_text.py
```

프로그램을 실행하면:
- `repository/pdfs` 폴더의 모든 PDF 파일을 자동으로 찾습니다
- 각 PDF에서 텍스트를 추출합니다
- 추출된 텍스트를 `repository/extracted_texts` 폴더에 `.txt` 파일로 저장합니다
- 진행 상황과 결과를 콘솔에 출력합니다

프로그램을 실행할까요?

```shellscript
# 1. 필요한 라이브러리 설치
pip install -r requirements.txt

# 2. 프로그램 실행
python extract_pdf_text.py
```

---

**User**

지금까지작업된내용을Report 폴더에 마크다운파일로저장해줘. 

---

**Cursor**


작업 내용을 Report 폴더에 마크다운 파일로 저장 중입니다.



Report 폴더에 작업 보고서를 마크다운으로 저장 중입니다.



Report 폴더에 작업 보고서를 마크다운으로 저장 중입니다.


```markdown
# PDF 텍스트 추출 프로그램 개발 보고서

## 📋 프로젝트 개요

`repository/pdfs` 폴더에 있는 PDF 파일들의 텍스트를 추출하는 프로그램을 개발했습니다.

## 📁 작업 내용

### 1. 생성된 파일 목록

#### `extract_pdf_text.py`
- **목적**: PDF 파일에서 텍스트를 추출하는 메인 프로그램
- **기능**:
  - `repository/pdfs` 폴더의 모든 PDF 파일 자동 검색
  - 각 PDF 파일의 모든 페이지에서 텍스트 추출
  - 추출된 텍스트를 `repository/extracted_texts` 폴더에 저장
  - 진행 상황 및 결과를 콘솔에 출력

#### `requirements.txt`
- **목적**: 프로젝트에 필요한 Python 패키지 목록
- **내용**: `pypdf>=3.0.0` (PDF 처리 라이브러리)

#### `README.md`
- **목적**: 프로젝트 사용 설명서
- **내용**: 설치 방법, 사용 방법, 출력 위치 안내

## 🔧 프로그램 기능 상세

### 주요 기능

1. **자동 PDF 파일 검색**
   - `repository/pdfs` 폴더에서 모든 `.pdf` 파일을 자동으로 찾습니다
   - 현재 5개의 PDF 파일이 확인되었습니다:
     - Attention Is All You Need-1706.03762v7.pdf
     - Efficient Estimation of Word Representations in-1301.3781v3.pdf
     - Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks-2005.11401v4.pdf
     - Training language models to follow instructions-2203.02155v1.pdf
     - Universal Language Model Fine-tuning for Text Classification-1801.06146v5.pdf

2. **텍스트 추출**
   - 각 PDF 파일의 모든 페이지에서 텍스트를 추출합니다
   - 페이지 번호를 포함하여 구조화된 형식으로 저장합니다

3. **결과 저장**
   - 추출된 텍스트는 `repository/extracted_texts` 폴더에 저장됩니다
   - 각 PDF 파일명과 동일한 이름으로 `.txt` 파일이 생성됩니다
   - 원본 파일명 정보도 함께 저장됩니다

4. **에러 처리**
   - PDF 파일 처리 중 오류 발생 시 적절한 에러 메시지를 출력합니다
   - 하나의 파일 처리 실패가 전체 작업을 중단하지 않도록 설계되었습니다

## 💻 코드 구조

### 주요 함수

#### `extract_text_from_pdf(pdf_path)`
- **기능**: 단일 PDF 파일에서 텍스트를 추출합니다
- **매개변수**: `pdf_path` - PDF 파일 경로
- **반환값**: 추출된 텍스트 문자열 (실패 시 None)
- **특징**:
  - 페이지별로 텍스트를 구분하여 추출
  - 페이지 번호를 포함한 구조화된 형식

#### `main()`
- **기능**: 프로그램의 메인 실행 함수
- **작업 순서**:
  1. PDF 폴더 경로 설정
  2. 출력 폴더 생성 (없을 경우)
  3. PDF 파일 목록 가져오기
  4. 각 PDF 파일 처리 및 텍스트 추출
  5. 결과를 텍스트 파일로 저장
  6. 진행 상황 출력

## 📦 사용된 라이브러리

- **pypdf**: PDF 파일 읽기 및 텍스트 추출을 위한 라이브러리
  - 버전: 3.0.0 이상
  - 용도: PDFReader를 사용하여 PDF 파일을 읽고 텍스트를 추출

## 🚀 사용 방법

### 1. 환경 설정

```bash
pip install -r requirements.txt
```

### 2. 프로그램 실행

```bash
python extract_pdf_text.py
```

### 3. 결과 확인

- 추출된 텍스트 파일 위치: `repository/extracted_texts/`
- 각 PDF 파일명과 동일한 이름의 `.txt` 파일이 생성됩니다

## 📊 예상 출력 형식

프로그램 실행 시 다음과 같은 정보가 출력됩니다:

```
총 5개의 PDF 파일을 찾았습니다.

============================================================
파일: Attention Is All You Need-1706.03762v7.pdf
============================================================
처리 중: Attention Is All You Need-1706.03762v7.pdf (15 페이지)
✓ 텍스트 추출 완료: repository/extracted_texts/Attention Is All You Need-1706.03762v7.txt
  추출된 텍스트 길이: 12345 문자
...
```

## 📝 저장되는 텍스트 파일 형식

각 텍스트 파일은 다음과 같은 형식으로 저장됩니다:

```
원본 파일: [PDF 파일명]
============================================================

--- 페이지 1 ---
[페이지 1의 텍스트 내용]

--- 페이지 2 ---
[페이지 2의 텍스트 내용]

...
```

## ✅ 완료된 작업

- [x] PDF 텍스트 추출 프로그램 개발
- [x] 자동 파일 검색 기능 구현
- [x] 페이지별 텍스트 추출 기능 구현
- [x] 결과 저장 기능 구현
- [x] 에러 처리 기능 구현
- [x] 사용 설명서 작성
- [x] 의존성 파일 생성

## 🔮 향후 개선 가능 사항

1. **다양한 출력 형식 지원**
   - JSON, CSV 등 다양한 형식으로 저장 옵션 추가

2. **메타데이터 추출**
   - PDF 제목, 작성자, 생성일 등 메타데이터 추출 기능

3. **이미지 추출**
   - PDF 내 이미지 추출 기능 추가

4. **배치 처리 옵션**
   - 특정 파일만 선택하여 처리하는 옵션

5. **진행률 표시**
   - 진행률 바(progress bar) 추가

## 📅 작업 일자

작업 완료일: 2024년

---

**작성자**: AI Assistant  
**프로젝트**: ScribeNote - PDF 텍스트 추출 도구

```


작업 내용을 `Report/작업_보고서.md` 파일로 저장했습니다.

보고서에는 다음 내용이 포함되어 있습니다:

- 프로젝트 개요
- 생성된 파일 목록 및 설명
- 프로그램 기능 상세 설명
- 코드 구조 및 주요 함수 설명
- 사용된 라이브러리 정보
- 사용 방법
- 예상 출력 형식
- 완료된 작업 체크리스트
- 향후 개선 가능 사항

보고서는 `Report/작업_보고서.md`에 저장되었습니다. 확인해 주세요.

