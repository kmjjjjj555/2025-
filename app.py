import streamlit as st
import openai
from PIL import Image
import io
import base64

# 페이지 설정 (반드시 최상단에 위치해야 함)
st.set_page_config(
    page_title="분리수거 가이드",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# OpenAI API 키 설정 (Streamlit Secrets 사용)
def get_openai_api_key():
    """Streamlit secrets에서 API 키 가져오기"""
    try:
        if hasattr(st, 'secrets'):
            if "openai" in st.secrets and "api_key" in st.secrets["openai"]:
                return st.secrets["openai"]["api_key"]
    except (KeyError, FileNotFoundError, AttributeError, TypeError):
        pass
    return None

OPENAI_API_KEY = get_openai_api_key()

# 세션 상태 초기화
if 'camera_opened' not in st.session_state:
    st.session_state.camera_opened = False
if 'uploaded_image' not in st.session_state:
    st.session_state.uploaded_image = None
if 'analysis_result' not in st.session_state:
    st.session_state.analysis_result = None

# 주의사항 함수
def show_warnings():
    st.sidebar.title("⚠️ 주의사항")
    
    st.sidebar.subheader("📸 촬영 시 주의사항")
    st.sidebar.markdown("""
    1. 물건은 하나만 보이게 하기
    2. 물건의 일부분만 보이게 하지 말고 물건의 전체가 보이게 하기
    3. 배경이 깔끔할수록 인식하는데 더 쉽고 정보가 정확해집니다.
    """)
    
    st.sidebar.subheader("📋 결과 활용시 주의사항")
    st.sidebar.markdown("""
    1. 분리수거 방법은 지역마다 다르니 참고해주세요
    2. 사진이 제대로 찍히지 않았을시 잘못된 정보일 수 있습니다
    3. 일부 품목들은 규정이 명확하지 않으니 불확실한 경우 추가 확인을 해주세요
    """)

# AI 이미지 분석 함수
def analyze_waste(image):
    """OpenAI Vision API를 사용하여 쓰레기 이미지를 분석하고 분리수거 방법을 제공"""
    try:
        # 이미지를 base64로 변환
        buffered = io.BytesIO()
        image.save(buffered, format="PNG")
        image_bytes = buffered.getvalue()
        image_base64 = base64.b64encode(image_bytes).decode('utf-8')
        
        # OpenAI Vision API 호출
        if not OPENAI_API_KEY:
            return "오류: OpenAI API 키가 설정되지 않았습니다. .streamlit/secrets.toml 파일에 API 키를 설정해주세요."
        
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": """당신은 한국의 분리수거 전문가입니다. 
                    사용자가 보낸 쓰레기 사진을 보고 다음 정보를 제공해주세요:
                    1. 쓰레기의 종류와 이름
                    2. 어떤 분리수거함에 버려야 하는지 (일반쓰레기, 재활용품, 음식물쓰레기 등)
                    3. 버리는 방법 (세척 여부, 라벨 제거 여부 등)
                    4. 추가 주의사항
                    
                    한국의 분리수거 기준을 참고하여 정확하고 상세하게 답변해주세요.
                    답변은 친절하고 이해하기 쉽게 작성해주세요."""
                },
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": "이 쓰레기는 어떻게 분리수거해야 하나요? 자세히 설명해주세요."
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{image_base64}"
                            }
                        }
                    ]
                }
            ],
            max_tokens=1000
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        return f"오류가 발생했습니다: {str(e)}\n\nOpenAI API 키가 올바르게 설정되었는지 확인해주세요."

# 메인 UI
def main():
    st.title("♻️ 분리수거 가이드")
    st.markdown("---")
    
    # 사이드바에 주의사항 항상 표시
    show_warnings()
    
    # 메인 컨텐츠 영역
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📸 사진 촬영")
        
        # 카메라 버튼
        if st.button("📷 카메라 열기", width='stretch', type="primary", key="camera_btn"):
            st.session_state.camera_opened = True
            st.rerun()
        
        # 카메라 입력
        if st.session_state.camera_opened:
            st.info("카메라가 활성화되었습니다. 아래에서 사진을 촬영하거나 파일을 업로드하세요.")
            
            # 카메라 입력 또는 파일 업로드
            camera_image = st.camera_input("쓰레기 사진을 찍어주세요", key="camera_input")
            file_upload = st.file_uploader("또는 파일을 업로드하세요", type=['png', 'jpg', 'jpeg'], key="file_uploader")
            
            if camera_image:
                st.session_state.uploaded_image = Image.open(camera_image)
                st.session_state.camera_opened = False
                st.session_state.analysis_result = None  # 새 이미지 업로드 시 결과 초기화
                st.success("사진이 촬영되었습니다!")
                st.rerun()
                
            elif file_upload:
                st.session_state.uploaded_image = Image.open(file_upload)
                st.session_state.camera_opened = False
                st.session_state.analysis_result = None  # 새 이미지 업로드 시 결과 초기화
                st.success("사진이 업로드되었습니다!")
                st.rerun()
    
    with col2:
        st.subheader("🔍 분석 결과")
        
        # 업로드된 이미지가 있는 경우
        if st.session_state.uploaded_image:
            st.image(st.session_state.uploaded_image, caption="업로드된 이미지", width='stretch')
            
            # 분석 버튼
            if not st.session_state.analysis_result:
                if st.button("🔎 분리수거 방법 분석하기", width='stretch', type="primary", key="analyze_btn"):
                    with st.spinner("AI가 이미지를 분석 중입니다..."):
                        st.session_state.analysis_result = analyze_waste(st.session_state.uploaded_image)
                        st.rerun()
            
            # 분석 결과 표시
            if st.session_state.analysis_result:
                st.markdown("### 📋 분리수거 가이드")
                st.info(st.session_state.analysis_result)
                
                # 다시 시작 버튼
                if st.button("🔄 새로 시작하기", width='stretch', key="reset_btn"):
                    st.session_state.uploaded_image = None
                    st.session_state.analysis_result = None
                    st.session_state.camera_opened = False
                    st.rerun()
        else:
            st.info("👈 왼쪽에서 카메라 버튼을 눌러 사진을 촬영하거나 업로드하세요.")
    
    # 하단 안내
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray;'>
        <p>💡 더 자세한 정보는 <a href='https://wasteguide.or.kr/' target='_blank'>쓰레기정보안내</a>를 참고하세요</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()

