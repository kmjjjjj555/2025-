# ♻️ 분리수거 가이드 웹페이지

## 프로젝트 개요

이 프로젝트는 사용자가 쓰레기 사진을 찍어 업로드하면, AI가 이미지를 분석하여 올바른 분리수거 방법을 안내해주는 Streamlit 기반 웹 애플리케이션입니다.

### 주요 기능

- 📸 **카메라 연동**: 웹캠을 통해 쓰레기 사진을 직접 촬영
- 📁 **파일 업로드**: 저장된 이미지 파일 업로드 지원
- 🤖 **AI 이미지 분석**: OpenAI GPT-4 Vision API를 활용한 쓰레기 인식 및 분류
- 📋 **분리수거 가이드**: 인식된 쓰레기의 올바른 분리수거 방법 상세 안내
- ⚠️ **주의사항 제공**: 촬영 시 주의사항 및 결과 활용 시 주의사항 안내

### 기술 스택

- **Frontend**: Streamlit
- **AI/ML**: OpenAI GPT-4 Vision API
- **Image Processing**: Pillow (PIL)
- **Language**: Python 3.8+

## 설치 및 실행 방법

### 1. 필수 요구사항

- Python 3.8 이상
- OpenAI API 키 (https://platform.openai.com/api-keys 에서 발급)

### 2. 프로젝트 설정

```bash
# 1. 프로젝트 디렉토리로 이동
cd "D:\김명진 분리수거"

# 2. 가상환경 생성 (선택사항, 권장)
python -m venv venv

# 3. 가상환경 활성화
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. 필요한 패키지 설치
pip install -r requirements.txt
```

### 3. API 키 설정 (Streamlit Secrets 사용)

1. `.streamlit/secrets.toml.example` 파일을 `.streamlit/secrets.toml`로 복사합니다:
   ```bash
   # Windows PowerShell
   Copy-Item .streamlit\secrets.toml.example .streamlit\secrets.toml
   
   # 또는 수동으로 .streamlit 폴더에 secrets.toml 파일 생성
   ```

2. `.streamlit/secrets.toml` 파일을 열어서 OpenAI API 키를 입력합니다:
   ```toml
   [openai]
   api_key = "sk-your-actual-api-key-here"
   ```

**보안 참고사항:**
- `secrets.toml` 파일은 절대 공유하거나 Git에 커밋하지 마세요
- `.gitignore` 파일에 `secrets.toml`이 자동으로 제외됩니다
- Streamlit의 secrets 기능은 로컬 개발과 배포 환경 모두에서 안전하게 사용할 수 있습니다

### 4. 애플리케이션 실행

```bash
streamlit run app.py
```

실행 후 브라우저에서 자동으로 열리며, 기본 주소는 `http://localhost:8501` 입니다.

## 사용 방법

1. **주의사항 확인**: 왼쪽 사이드바에서 촬영 시 주의사항과 결과 활용 시 주의사항을 확인합니다.

2. **카메라 열기**: 메인 화면 왼쪽의 "📷 카메라 열기" 버튼을 클릭합니다.

3. **사진 촬영/업로드**: 
   - 웹캠을 통해 직접 사진을 촬영하거나
   - 파일 업로드 버튼을 통해 이미지 파일을 업로드합니다.

4. **분석하기**: 업로드된 사진이 표시되면 "🔎 분리수거 방법 분석하기" 버튼을 클릭합니다.

5. **결과 확인**: AI가 분석한 분리수거 방법을 확인합니다.

6. **새로 시작**: "🔄 새로 시작하기" 버튼을 클릭하여 새로운 사진을 분석할 수 있습니다.

## 주의사항

### 촬영 시 주의사항
1. 물건은 하나만 보이게 하기
2. 물건의 일부분만 보이게 하지 말고 물건의 전체가 보이게 하기
3. 배경이 깔끔할수록 인식하는데 더 쉽고 정보가 정확해집니다.

### 결과 활용시 주의사항
1. 분리수거 방법은 지역마다 다르니 참고해주세요
2. 사진이 제대로 찍히지 않았을시 잘못된 정보일 수 있습니다
3. 일부 품목들은 규정이 명확하지 않으니 불확실한 경우 추가 확인을 해주세요

## 참고 자료

- [쓰레기정보안내](https://wasteguide.or.kr/) - 한국의 분리수거 기준 참고
- [OpenAI API 문서](https://platform.openai.com/docs) - API 사용법 참고

## 문제 해결

### OpenAI API 오류
- `.streamlit/secrets.toml` 파일에 올바른 API 키가 설정되었는지 확인하세요.
- `secrets.toml` 파일의 형식이 올바른지 확인하세요 (TOML 형식).
- API 키에 충분한 크레딧이 있는지 확인하세요.

### 카메라가 작동하지 않는 경우
- 브라우저에서 카메라 권한을 허용했는지 확인하세요.
- 파일 업로드 기능을 대신 사용할 수 있습니다.

## 라이선스

이 프로젝트는 교육 및 개인 사용 목적으로 제작되었습니다.

