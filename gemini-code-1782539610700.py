import streamlit as st

st.set_page_config(page_title="국어 서논술형 자동 채점 시스템", layout="wide")

st.title("📝 제2회 고사 대비 서논술형 자동 채점 시스템")
st.caption("설명 방법과 매체의 복합양식성 실전 적용 문항 (1~3 세트)")
st.markdown("---")

# 세션 상태 초기화 (채점 결과 저장용)
if "results" not in st.session_state:
    st.session_state.results = {}

# 사이드바에서 문항 세트 선택
menu = st.sidebar.selectbox("📌 채점할 문항 세트를 선택하세요", ["실전 적용 - 1", "실전 적용 - 2", "실전 적용 - 3"])

# Helper function: 핵심 키워드 중 하나라도 포함되어 있는지 검사
def any_keywords_in(text, keywords):
    return any(kw in text.replace(" ", "") for kw in keywords)

# Helper function: 모든 필수 키워드가 포함되어 있는지 검사
def all_keywords_in(text, keywords):
    return all(kw in text.replace(" ", "") for kw in keywords)

# --- [실전 적용 - 1] 채점 로직 ---
if menu == "실전 적용 - 1":
    st.header("🍏 [실전 적용 - 1] 사회적 촉진과 사회적 억제")
    
    st.subheader("[서·논술형 1] 표 빈칸 채우기 (각 1점, 총 3점)")
    col1, col2, col3 = st.columns(3)
    with col1:
        q1_1 = st.text_input("(1) 과제의 특성 (쉬운 과제 측면)", key="q1_1")
    with col2:
        q1_2 = st.text_input("(2) 환경 및 방법 (어려운 과제 측면)", key="q1_2")
    with col3:
        st.write("") # 패딩
        q1_3 = st.text_input("(3) 관련된 심리 현상", key="q1_3")
        
    st.subheader("[서·논술형 2] 설명문 작성하기 (총 4점)")
    st.info("**주어진 첫 문장:** 과제의 특성과 난이도에 따라 우리의 학습 효율을 높이는 방법은 다르게 적용되어야 한다.")
    q2_1 = st.text_area("(1) 이어지는 문장 1 (설명 방법 명칭 포함)", height=70, key="q2_1")
    q2_2 = st.text_area("(2) 이어지는 문장 2 (설명 방법 명칭 포함)", height=70, key="q2_2")
    
    st.subheader("[서·논술형 3] 영상 기획안 작성하기 (각 1.5점, 총 6점)")
    st.warning("⚠️ [장면 2] 어려운 과제를 할 때에 대한 연출 계획 및 효과를 작성하세요.")
    col_a, col_b = st.columns(2)
    with col_a:
        q3_a = st.text_area("(1) 시각 요소 (Ⓐ)", height=80, key="q3_a")
        q3_a_eff = st.text_area("시각 요소 (Ⓐ)의 효과", height=80, key="q3_a_eff")
    with col_b:
        q3_b = st.text_area("(2) 청각 요소 (Ⓑ)", height=80, key="q3_b")
        q3_b_eff = st.text_area("청각 요소 (Ⓑ)의 효과", height=80, key="q3_b_eff")

    if st.button("실전 적용 - 1 답안 채점하기", type="primary"):
        # 1번 채점
        score1 = 0
        r1_1 = "❌ 오답 (과제 난이도/친숙도 특성 미기재)"
        if any_keywords_in(q1_1, ["쉬운", "노력", "친숙", "좋아하"]):
            score1 += 1; r1_1 = "✅ 정답 (1점)"
            
        r1_2 = "❌ 오답 (혼자 집중하는 행위/시간 미기재)"
        if any_keywords_in(q1_2, ["혼자", "스스로", "타인의방해없이"]) and any_keywords_in(q1_2, ["집중", "연습", "익숙"]):
            score1 += 1; r1_2 = "✅ 정답 (1점)"
            
        r1_3 = "❌ 오답 (정확한 심리학 용어 미기재)"
        if "사회적억제" in q1_3.replace(" ", ""):
            score1 += 1; r1_3 = "✅ 정답 (1점)"
            
        # 2번 채점
        score2 = 0
        r2_1 = "❌ 오답 (조건 미충족)"
        # 방법 판별 (괄호 용어가 없어도 의미가 통하면 인정)
        is_ex = any_keywords_in(q2_1, ["예를들어", "예를들면", "예시", "두부", "메주", "간장"]) or "예시" in q2_1
        has_kw_1 = any_keywords_in(q2_1, ["쉬운", "노력", "친숙"]) and any_keywords_in(q2_1, ["커피숍", "도서관", "모임", "함께"])
        if is_ex and has_kw_1:
            score2 += 2; r2_1 = "✅ 정답 (2점) [쉬운 과제의 예시 구성 우수]"
            
        r2_2 = "❌ 오답 (조건 미충족)"
        is_contra = any_keywords_in(q2_2, ["반면", "이와달리", "반대로", "대조"]) or "대조" in q2_2
        has_kw_2 = any_keywords_in(q2_2, ["어렵", "도전"]) and any_keywords_in(q2_2, ["혼자", "차분"])
        if is_contra and has_kw_2:
            score2 += 2; r2_2 = "✅ 정답 (2점) [어려운 과제의 대조 구성 우수]"
            
        # 3번 채점 (오개념 필터: 백색소음, 대화, 모임 등 쉬운 과제 특성을 어려운 과제에 쓰면 오답)
        score3 = 0.0
        r3_a = "❌ 오답"; r3_ae = "❌ 오답"; r3_b = "❌ 오답"; r3_be = "❌ 오답"
        
        wrong_concept_1 = any_keywords_in(q3_a, ["도서관", "친구", "모임", "함께", "시끌", "백색소음"])
        wrong_concept_2 = any_keywords_in(q3_b, ["도서관", "친구", "모임", "함께", "시끌", "백색소음"])
        
        if not wrong_concept_1:
            if any_keywords_in(q3_a, ["혼자", "독립", "방", "홀로"]): score3 += 1.5; r3_a = "✅ 정답 (1.5점)"
            if any_keywords_in(q3_a_eff, ["혼자", "스스로"]) and any_keywords_in(q3_a_eff, ["효율", "능률", "집중"]): score3 += 1.5; r3_ae = "✅ 정답 (1.5점)"
        else:
            r3_a = "❌ 오답 (오개념: 쉬운 과제의 환경을 어려운 과제에 적용)"; r3_ae = "❌ 오답 (시각 연출 오류로 인한 채점 불가)"
            
        if not wrong_concept_2:
            if any_keywords_in(q3_b, ["고요", "조용", "소음차단", "무음"]): score3 += 1.5; r3_b = "✅ 정답 (1.5점)"
            if any_keywords_in(q3_b_eff, ["차분", "집중", "익숙"]): score3 += 1.5; r3_be = "✅ 정답 (1.5점)"
        else:
            r3_b = "❌ 오답 (오개념: 쉬운 과제의 청각 환경을 어려운 과제에 적용)"; r3_be = "❌ 오답 (청각 연출 오류로 인한 채점 불가)"
            
        # 결과 출력
        st.success(f"💯 총점: {score1 + score2 + score3} / 13.0 점")
        st.markdown(f"""
        - **[서논 1] 결과 (총 {score1}점):** (1) {r1_1} | (2) {r1_2} | (3) {r1_3}
        - **[서논 2] 결과 (총 {score2}점):** 문장1: {r2_1} | 문장2: {r2_2}
        - **[서논 3] 결과 (총 {score3}점):** 시각: {r3_a} | 시각효과: {r3_ae} | 청각: {r3_b} | 청각효과: {r3_be}
        """)

# --- [실전 적용 - 2] 채점 로직 ---
elif menu == "실전 적용 - 2":
    st.header("⚡ [실전 적용 - 2] 정전기의 특징")
    
    st.subheader("[서·논술형 1] 표 빈칸 채우기 (각 1점, 총 3점)")
    col1, col2, col3 = st.columns(3)
    with col1:
        q1_1 = st.text_input("(1) 물의 상태에 비유", key="q2_q1_1")
    with col2:
        q1_2 = st.text_input("(2) 전하의 상태", key="q2_q1_2")
    with col3:
        q1_3 = st.text_input("(3) 위험성 여부", key="q2_q1_3")
        
    st.subheader("[서·논술형 2] 설명문 작성하기 (총 4점)")
    st.info("**주어진 첫 문장:** 겨울철에 흔히 겪는 정전기는 우리가 평소 집에서 사용하는 전기와는 다른 뚜렷한 특징이 있다.")
    q2_1 = st.text_area("(1) 이어지는 문장 1", height=70, key="q2_q2_1")
    q2_2 = st.text_area("(2) 이어지는 문장 2", height=70, key="q2_q2_2")
    
    st.subheader("[서·논술형 3] 영상 기획안 작성하기 (각 1.5점, 총 6점)")
    st.warning("⚠️ [장면 2] 정전기 (고여 있는 물)에 대한 연출 계획 및 효과를 작성하세요.")
    col_a, col_b = st.columns(2)
    with col_a:
        q3_a = st.text_area("(1) 시각 요소 (Ⓐ)", height=80, key="q2_q3_a")
        q3_a_eff = st.text_area("시각 요소 (Ⓐ)의 효과", height=80, key="q2_q3_a_eff")
    with col_b:
        q3_b = st.text_area("(2) 청각 요소 (Ⓑ)", height=80, key="q2_q3_b")
        q3_b_eff = st.text_area("청각 요소 (Ⓑ)의 효과", height=80, key="q2_q3_b_eff")

    if st.button("실전 적용 - 2 답안 채점하기", type="primary"):
        # 1번 채점
        score1 = 0
        r1_1 = "❌ 오답 ('높은 곳'과 '고여 있는 물' 필수 반영)"
        if "고여있는물" in q1_1.replace(" ", "") and "높은" in q1_1:
            score1 += 1; r1_1 = "✅ 정답 (1점)"
            
        r1_2 = "❌ 오답 (머물러 있음 / 이동하지 않음 미기재)"
        if any_keywords_in(q1_2, ["머물러", "이동하지않", "정지"]):
            score1 += 1; r1_2 = "✅ 정답 (1점)"
            
        r1_3 = "❌ 오답 (결론: 위험하지 않다는 방향성이 드러나야 함)"
        if any_keywords_in(q1_3, ["위험하지않", "안전", "피해가없"]):
            score1 += 1; r1_3 = "✅ 정답 (1점)"
            
        # 2번 채점 (외부과학지식 마찰전기, 습도 등 차단 필터)
        score2 = 0
        r2_1 = "❌ 오답 (조건 미충족)"; r2_2 = "❌ 오답 (조건 미충족)"
        
        has_ext_knowledge = any_keywords_in(q2_1+q2_2, ["마찰", "습도", "건조", "섬유유연제"])
        
        if not has_ext_knowledge:
            # 문장 1: 정의 검사
            is_def = any_keywords_in(q2_1, ["이란", "뜻한다", "말한다", "정의"]) or "정의" in q2_1
            has_kw_1 = any_keywords_in(q2_1, ["전하", "정지", "분포", "변화하지않"]) or "머물러있는전기" in q2_1.replace(" ", "")
            if is_def and has_kw_1:
                score2 += 2; r2_1 = "✅ 정답 (2점) [정의 구현 우수]"
                
            # 문장 2: 비교대조 검사
            is_comp = any_keywords_in(q2_2, ["반면", "이와달리", "비교", "대조", "라면"]) or "대조" in q2_2
            has_kw_2 = any_keywords_in(q2_2, ["흐르는물", "고여있는물"]) and any_keywords_in(q2_2, ["이동", "머물"])
            if is_comp and has_kw_2:
                score2 += 2; r2_2 = "✅ 정답 (2점) [비교와 대조 구현 우수]"
        else:
            r2_1 = "❌ 오답 (지문에 없는 외부 배경지식 활용 조건 위반)"; r2_2 = "❌ 오답 (지문에 없는 외부 배경지식 활용 조건 위반)"
            
        # 3번 채점 (오개념 필터: 폭포수, 흐르는 물, 콸콸 등 실생활 전기의 특성을 정전기에 쓰면 오답)
        score3 = 0.0
        r3_a = "❌ 오답"; r3_ae = "❌ 오답"; r3_b = "❌ 오답"; r3_be = "❌ 오답"
        
        wrong_concept_1 = any_keywords_in(q3_a, ["폭포", "콸콸", "흐르는", "쏟아져", "역동적"])
        wrong_concept_2 = any_keywords_in(q3_b, ["거세", "웅장", "물소리", "콰아"])
        
        if not wrong_concept_1:
            if any_keywords_in(q3_a, ["높은", "댐", "호수", "산"]) and any_keywords_in(q3_a, ["고여", "멈추", "갇혀"]): score3 += 1.5; r3_a = "✅ 정답 (1.5점)"
            if any_keywords_in(q3_a_eff, ["전하", "이동하지", "머물러"]) and "시각" in q3_a_eff: score3 += 1.5; r3_ae = "✅ 정답 (1.5점)"
        else:
            r3_a = "❌ 오답 (오개념: 흐르는 물의 역동성을 정전기에 적용)"; r3_ae = "❌ 오답 (시각 연출 오류)"
            
        if not wrong_concept_2:
            if any_keywords_in(q3_b, ["고요", "조용", "소리없", "무음", "바람소리만"]): score3 += 1.5; r3_b = "✅ 정답 (1.5점)"
            if any_keywords_in(q3_b_eff, ["조용", "정(靜)", "이동하지"]) and "청각" in q3_b_eff: score3 += 1.5; r3_be = "✅ 정답 (1.5점)"
        else:
            r3_b = "❌ 오답 (오개념: 실생활 전기의 웅장한 소리를 정전기에 적용)"; r3_be = "❌ 오답 (청각 연출 오류)"
            
        # 결과 출력
        st.success(f"💯 총점: {score1 + score2 + score3} / 13.0 점")
        st.markdown(f"""
        - **[서논 1] 결과 (총 {score1}점):** (1) {r1_1} | (2) {r1_2} | (3) {r1_3}
        - **[서논 2] 결과 (총 {score2}점):** 문장1: {r2_1} | 문장2: {r2_2}
        - **[서논 3] 결과 (총 {score3}점):** 시각: {r3_a} | 시각효과: {r3_ae} | 청각: {r3_b} | 청각효과: {r3_be}
        """)

# --- [실전 적용 - 3] 채점 로직 ---
elif menu == "실전 적용 - 3":
    st.header("🎨 [실전 적용 - 3] 인공 지능이 그린 그림의 가치")
    
    st.subheader("[서·논술형 1] 표 빈칸 채우기 (각 1점, 총 3점)")
    col1, col2, col3 = st.columns(3)
    with col1:
        q1_1 = st.text_input("(1) 올림픽 경기에 비유", key="q3_q1_1")
    with col2:
        q1_2 = st.text_input("(2) 예술로 볼 수 있는가(근거 포함)", key="q3_q1_2")
    with col3:
        q1_3 = st.text_input("(3) 예술로서의 가치", key="q3_q1_3")
        
    st.subheader("[서·논술형 2] 설명문 작성하기 (총 4점)")
    st.info("**주어진 첫 문장:** 인공 지능이 그린 그림이 늘어나는 요즘, 우리는 이 작품들을 어떤 눈으로 바라봐야 할지 올바르게 생각해야 한다.")
    q2_1 = st.text_area("(1) 이어지는 문장 1", height=70, key="q3_q2_1")
    q2_2 = st.text_area("(2) 이어지는 문장 2", height=70, key="q3_q2_2")
    
    st.subheader("[서·논술형 3] 영상 기획안 작성하기 (각 1.5점, 총 6점)")
    st.warning("⚠️ [장면 2] 마음에 울림을 주는 진정한 예술(인간 측면)에 대한 연출 계획 및 효과를 작성하세요.")
    col_a, col_b = st.columns(2)
    with col_a:
        q3_a = st.text_area("(1) 시각 요소 (Ⓐ)", height=80, key="q3_q3_a")
        q3_a_eff = st.text_area("시각 요소 (Ⓐ)의 효과", height=80, key="q3_q3_a_eff")
    with col_b:
        q3_b = st.text_area("(2) 청각 요소 (Ⓑ)", height=80, key="q3_q3_b")
        q3_b_eff = st.text_area("청각 요소 (Ⓑ)의 효과", height=80, key="q3_q3_b_eff")

    if st.button("실전 적용 - 3 답안 채점하기", type="primary"):
        # 1번 채점
        score1 = 0
        r1_1 = "❌ 오답 (로봇 및 피겨스케이팅/마음 비유 핵심어 유실)"
        if "로봇" in q1_1 and any_keywords_in(q1_1, ["피겨", "울리지", "감동이없"]):
            score1 += 1; r1_1 = "✅ 정답 (1점)"
            
        r1_2 = "❌ 오답 (결론 '예술로 보기 어렵다' 및 핵심 근거인 '감정, 철학 부재' 미기재)"
        if any_keywords_in(q1_2, ["감정", "철학", "이야기"]) and any_keywords_in(q1_2, ["없기때문", "어렵다", "아니다"]):
            score1 += 1; r1_2 = "✅ 정답 (1점)"
            
        r1_3 = "❌ 오답 (의의: 미술계 변화 또는 범주 확장 미기재)"
        if any_keywords_in(q1_3, ["변화", "확장", "상징"]):
            score1 += 1; r1_3 = "✅ 정답 (1점)"
            
        # 2번 채점 (외부지식 딥러닝, 저작권 차단 필터)
        score2 = 0
        r2_1 = "❌ 오답 (조건 미충족)"; r2_2 = "❌ 오답 (조건 미충족)"
        
        has_ext_knowledge = any_keywords_in(q2_1+q2_2, ["딥러닝", "저작권", "수익", "4차산업"])
        
        if not has_ext_knowledge:
            # 문장 1: 분석 검사 (내외부 요소를 최소 2개 이상 쪼개어 서술했는지 확인)
            is_anal = any_keywords_in(q2_1, ["이루어져", "나뉘며", "요소", "분석"]) or "분석" in q2_1
            # 쪼개진 요소들 검사
            components = ["감정", "철학", "경험", "관점", "환경"]
            found_comps = [c for c in components if c in q2_1]
            if (is_anal or len(found_comps) >= 2) and "인간" in q2_1:
                score2 += 2; r2_1 = "✅ 정답 (2점) [요소 분석 우수]"
                
            # 문장 2: 대조 검사
            is_comp = any_keywords_in(q2_2, ["반면", "이와달리", "대조", "반대로"]) or "대조" in q2_2
            has_kw_2 = any_keywords_in(q2_2, ["인공지능", "AI"]) and any_keywords_in(q2_2, ["알고리즘", "데이터", "감정이없"])
            if is_comp and has_kw_2:
                score2 += 2; r2_2 = "✅ 정답 (2점) [대조 구현 우수]"
        else:
            r2_1 = "❌ 오답 (지문에 없는 외부 지식 조건 위반)"; r2_2 = "❌ 오답 (지문에 없는 외부 지식 조건 위반)"
            
        # 3번 채점 (오개념 필터: 기계음, 메트로놈, 로봇, 알고리즘 등 AI의 특성을 인간 예술에 쓰면 오답)
        score3 = 0.0
        r3_a = "❌ 오답"; r3_ae = "❌ 오답"; r3_b = "❌ 오답"; r3_be = "❌ 오답"
        
        wrong_concept_1 = any_keywords_in(q3_a, ["로봇", "기계", "알고리즘", "데이터", "메트로놈"])
        wrong_concept_2 = any_keywords_in(q3_b, ["로봇", "기계", "알고리즘", "데이터", "메트로놈"])
        
        if not wrong_concept_1:
            if any_keywords_in(q3_a, ["화가", "인간", "선수"]) and any_keywords_in(q3_a, ["땀", "노력", "열정", "고뇌", "미소"]): score3 += 1.5; r3_a = "✅ 정답 (1.5점)"
            if any_keywords_in(q3_a_eff, ["감정", "철학", "경험", "종합적"]): score3 += 1.5; r3_ae = "✅ 정답 (1.5점)"
        else:
            r3_a = "❌ 오답 (오개념: AI의 정형화된 특성을 인간 예술에 적용)"; r3_ae = "❌ 오답 (시각 연출 오류)"
            
        if not wrong_concept_2:
            if any_keywords_in(q3_b, ["숨소리", "붓소리", "웅장", "따뜻", "음악"]): score3 += 1.5; r3_b = "✅ 정답 (1.5점)"
            if any_keywords_in(q3_b_eff, ["울림", "감동", "대조"]): score3 += 1.5; r3_be = "✅ 정답 (1.5점)"
        else:
            r3_b = "❌ 오답 (오개념: AI의 차가운 청각 환경을 인간 예술에 적용)"; r3_be = "❌ 오답 (청각 연출 오류)"
            
        # 결과 출력
        st.success(f"💯 총점: {score1 + score2 + score3} / 13.0 점")
        st.markdown(f"""
        - **[서논 1] 결과 (총 {score1}점):** (1) {r1_1} | (2) {r1_2} | (3) {r1_3}
        - **[서논 2] 결과 (총 {score2}점):** 문장1: {r2_1} | 문장2: {r2_2}
        - **[서논 3] 결과 (총 {score3}점):** 시각: {r3_a} | 시각효과: {r3_ae} | 청각: {r3_b} | 청각효과: {r3_be}
        """)