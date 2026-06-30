import streamlit as st
import pandas as pd

st.title("🎬 촬영장비 관리대장 통합 검색 시스템")
st.markdown("조건에 따라 여러 엑셀 파일을 업로드하고 AND 복합 검색을 수행합니다.")

# 조건 1 & 4: 엑셀 파일 복수 선택 가능
uploaded_files = st.file_uploader("엑셀 파일을 선택하세요 (다중 선택 가능)", type=["xlsx", "csv"], accept_multiple_files=True)

if uploaded_files:
    all_data = []
    header = None
    
    for file in uploaded_files:
        # 파일 형식에 따라 로드 (제공된 파일은 csv 형태이나 원본이 xlsx이므로 예외처리 포함)
        try:
            if file.name.endswith('.csv'):
                df = pd.read_csv(file)
            else:
                df = pd.read_excel(file)
            all_data.append(df)
        except Exception as e:
            st.error(f"파일을 읽는 중 오류가 발생했습니다: {file.name}")
            
    if all_data:
        # 데이터 통합
        combined_df = pd.concat(all_data, ignore_index=True)
        
        # 조건 2: 띄어쓰기 기준 AND 검색 구현
        search_query = st.text_input("검색어를 입력하세요 (띄어쓰기로 AND 검색 가능)", placeholder="예: 레코더 서울 김철수")
        
        if search_query:
            keywords = search_query.split() # 띄어쓰기 기준 분할
            filtered_df = combined_df.copy()
            
            # 모든 키워드가 행에 포함되어 있는지 검사 (AND 조건)
            for keyword in keywords:
                if keyword:
                    # 각 행을 문자열로 결합하여 키워드 포함 여부 확인
                    filtered_df = filtered_df[filtered_df.astype(str).apply(lambda row: row.str.contains(keyword, case=False).any(), axis=1)]
            
            # 조건 3: 머리행과 검색 결과 출력
            st.subheader(f"🔍 '{search_query}' 검색 결과 (총 {len(filtered_df)}건)")
            if not filtered_df.empty:
                st.dataframe(filtered_df) # 머리행과 함께 데이터 출력
            else:
                st.warning("검색 결과가 없습니다.")