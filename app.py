"""
혈당 계산기 - Streamlit 웹 애플리케이션
========================================
음식의 영양정보를 입력하면 인슐린 주입량을 계산합니다.

실행 방법:
    streamlit run app.py

의존성:
    - Python 3.8+
    - streamlit >= 1.28.0
"""

import streamlit as st
from calculator import calculate_insulin, validate_nutrition_input, InsulinResult

# 페이지 설정
st.set_page_config(
    page_title="혈당 계산기",
    page_icon="💉",
    layout="centered",
    initial_sidebar_state="expanded"
)

# 커스텀 CSS 스타일
st.markdown("""
<style>
    /* 메인 컨테이너 스타일 */
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
        color: white;
        margin-bottom: 2rem;
    }
    
    /* 결과 카드 스타일 */
    .result-card {
        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin: 1rem 0;
    }
    
    .result-value {
        font-size: 3rem;
        font-weight: bold;
        margin: 0.5rem 0;
    }
    
    /* 상세 정보 스타일 */
    .detail-item {
        background: #f8f9fa;
        padding: 0.8rem 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
        border-left: 4px solid #667eea;
    }
    
    /* 경고 박스 스타일 */
    .warning-box {
        background: #fff3cd;
        border: 1px solid #ffc107;
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    /* 면책조항 스타일 */
    .disclaimer {
        background: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 10px;
        padding: 1rem;
        margin-top: 2rem;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)


def render_sidebar() -> tuple[float, float, float]:
    """
    사이드바 렌더링 및 개인 설정값 반환
    
    Returns
    -------
    tuple[float, float, float]
        (탄수화물 비율, 단백질 비율, 지방 비율)
    """
    st.sidebar.header("⚙️ 개인 설정")
    st.sidebar.markdown("---")
    
    st.sidebar.markdown("""
    **인슐린 비율 조정**
    
    개인의 인슐린 민감도에 따라 비율을 조정하세요.
    (의료 전문가와 상담 후 설정 권장)
    """)
    
    carb_ratio = st.sidebar.slider(
        "탄수화물 비율 (1g당)",
        min_value=0.05,
        max_value=0.20,
        value=0.10,
        step=0.01,
        help="탄수화물 1g당 필요한 인슐린 단위"
    )
    
    protein_ratio = st.sidebar.slider(
        "단백질 비율 (1g당)",
        min_value=0.00,
        max_value=0.10,
        value=0.05,
        step=0.01,
        help="단백질 1g당 필요한 인슐린 단위 (지연 흡수)"
    )
    
    fat_ratio = st.sidebar.slider(
        "지방 비율 (1g당)",
        min_value=0.00,
        max_value=0.10,
        value=0.05,
        step=0.01,
        help="지방 1g당 필요한 인슐린 단위 (지연 흡수)"
    )
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("""
    **현재 설정 요약**
    - 탄수화물: `{:.2f}` 단위/g
    - 단백질: `{:.2f}` 단위/g
    - 지방: `{:.2f}` 단위/g
    """.format(carb_ratio, protein_ratio, fat_ratio))
    
    # 히스토리 기능 (session_state 활용)
    if "history" not in st.session_state:
        st.session_state.history = []
    
    if st.session_state.history:
        st.sidebar.markdown("---")
        st.sidebar.header("📋 계산 기록")
        for i, record in enumerate(reversed(st.session_state.history[-5:])):
            st.sidebar.markdown(f"""
            **#{len(st.session_state.history) - i}** - {record['insulin']:.2f} 단위
            - 탄수화물: {record['carb']}g
            - 단백질: {record['protein']}g
            - 지방: {record['fat']}g
            """)
        
        if st.sidebar.button("기록 지우기", use_container_width=True):
            st.session_state.history = []
            st.rerun()
    
    return carb_ratio, protein_ratio, fat_ratio


def render_result(result: InsulinResult, carb: float, protein: float, fat: float):
    """계산 결과 렌더링"""
    
    # 메인 결과 표시
    st.markdown(f"""
    <div class="result-card">
        <div>권장 인슐린 주입량</div>
        <div class="result-value">{result.total} 단위</div>
        <div>⚠️ 참고용 계산값입니다</div>
    </div>
    """, unsafe_allow_html=True)
    
    # 상세 정보 표시
    with st.expander("📊 계산 상세 정보", expanded=True):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric(
                label="🍞 탄수화물",
                value=f"{result.from_carb} 단위",
                delta=f"{carb}g 입력"
            )
        
        with col2:
            st.metric(
                label="🥩 단백질",
                value=f"{result.from_protein} 단위",
                delta=f"{protein}g 입력"
            )
        
        with col3:
            st.metric(
                label="🧈 지방",
                value=f"{result.from_fat} 단위",
                delta=f"{fat}g 입력"
            )
        
        # 비율 차트
        st.markdown("#### 영양소별 기여도")
        if result.total > 0:
            chart_data = {
                "영양소": ["탄수화물", "단백질", "지방"],
                "인슐린 (단위)": [result.from_carb, result.from_protein, result.from_fat]
            }
            st.bar_chart(chart_data, x="영양소", y="인슐린 (단위)", horizontal=True)


def main():
    """메인 애플리케이션"""
    
    # 헤더
    st.markdown("""
    <div class="main-header">
        <h1>🩺 혈당 계산기</h1>
        <p>음식의 영양정보를 입력하면 인슐린 주입량을 계산해드립니다</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 경고 메시지
    st.warning("""
    ⚠️ **중요 안내**
    
    이 계산기는 **참고용**으로만 사용해야 합니다.
    실제 인슐린 투여는 반드시 **의료 전문가와 상담** 후 결정하세요.
    """)
    
    # 사이드바에서 개인 설정 가져오기
    carb_ratio, protein_ratio, fat_ratio = render_sidebar()
    
    # 입력 폼
    st.subheader("📝 영양정보 입력")
    
    with st.form("nutrition_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**기본 정보**")
            total_content = st.number_input(
                "총 내용량 (g)",
                min_value=0.0,
                value=100.0,
                step=1.0,
                help="제품 포장에 표시된 총 내용량"
            )
            carbohydrate = st.number_input(
                "탄수화물 (g)",
                min_value=0.0,
                value=0.0,
                step=0.1,
                help="혈당에 가장 큰 영향을 미치는 영양소"
            )
            sugar = st.number_input(
                "당류 (g)",
                min_value=0.0,
                value=0.0,
                step=0.1,
                help="탄수화물 중 당류의 양"
            )
            protein = st.number_input(
                "단백질 (g)",
                min_value=0.0,
                value=0.0,
                step=0.1,
                help="지연 흡수되어 혈당에 영향"
            )
            sodium = st.number_input(
                "나트륨 (mg)",
                min_value=0.0,
                value=0.0,
                step=1.0,
                help="인슐린 계산에는 사용되지 않음"
            )
        
        with col2:
            st.markdown("**지방 정보**")
            fat = st.number_input(
                "지방 (g)",
                min_value=0.0,
                value=0.0,
                step=0.1,
                help="지연 흡수되어 혈당에 영향"
            )
            trans_fat = st.number_input(
                "트랜스지방 (g)",
                min_value=0.0,
                value=0.0,
                step=0.1,
                help="지방의 일부"
            )
            saturated_fat = st.number_input(
                "포화지방 (g)",
                min_value=0.0,
                value=0.0,
                step=0.1,
                help="지방의 일부"
            )
            cholesterol = st.number_input(
                "콜레스테롤 (mg)",
                min_value=0.0,
                value=0.0,
                step=1.0,
                help="인슐린 계산에는 사용되지 않음"
            )
        
        st.markdown("---")
        submitted = st.form_submit_button(
            "💉 인슐린 계산하기",
            use_container_width=True,
            type="primary"
        )
        
        if submitted:
            # 입력값 검증
            validation_error = validate_nutrition_input(
                total_content, carbohydrate, sugar,
                protein, fat, trans_fat, saturated_fat
            )
            
            if validation_error:
                st.error(f"❌ 입력 오류: {validation_error}")
            else:
                # 인슐린 계산
                try:
                    result = calculate_insulin(
                        carbohydrate=carbohydrate,
                        protein=protein,
                        fat=fat,
                        carb_ratio=carb_ratio,
                        protein_ratio=protein_ratio,
                        fat_ratio=fat_ratio
                    )
                    
                    # 히스토리에 저장
                    st.session_state.history.append({
                        "carb": carbohydrate,
                        "protein": protein,
                        "fat": fat,
                        "insulin": result.total
                    })
                    
                    # 결과 렌더링
                    render_result(result, carbohydrate, protein, fat)
                    
                except ValueError as e:
                    st.error(f"❌ 계산 오류: {str(e)}")
    
    # 면책 조항
    st.markdown("""
    <div class="disclaimer">
        <strong>⚠️ 면책 조항</strong><br><br>
        이 애플리케이션은 <strong>교육 및 참고 목적</strong>으로만 제공됩니다.<br>
        • 계산된 인슐린 양은 개인의 실제 필요량과 다를 수 있습니다.<br>
        • 실제 인슐린 투여는 반드시 의료 전문가의 지도 하에 이루어져야 합니다.<br>
        • 이 앱의 사용으로 인한 어떠한 건강 문제에 대해서도 책임지지 않습니다.<br>
        • 개인별 인슐린 대 탄수화물 비율은 의료 전문가와 상담하여 설정하세요.
    </div>
    """, unsafe_allow_html=True)
    
    # 푸터
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.9rem;">
        Made with ❤️ using Streamlit<br>
        <em>항상 건강하세요! 🏥</em>
    </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()

