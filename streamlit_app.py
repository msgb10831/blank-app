import streamlit as st

# 페이지 제목 설정
st.set_page_config(page_title="msgb cafe 키오스크", page_icon="☕", layout="centered")

# 데이터 정의
menu = ['아메리카노', '카페라떼', '바닐라라떼', '딸기라떼']
price = [4000, 5000, 5500, 6000]

# 상단 타이틀
st.title("☕ msgb cafe 키오스크")
st.markdown("---")

# 1. 메뉴판 보기 좋게 출력 (Layout 활용)
st.subheader("📋 메뉴판")
cols = st.columns(4) # 4개의 칸으로 나누기
for i in range(4):
    with cols[i]:
        st.info(f"**{menu[i]}**\n\n{price[i]:,}원")

st.markdown("---")

# 2. 사용자 입력 받기 (Selectbox와 Number Input 활용)
st.subheader("🛒 주문하기")

# 메뉴 선택 (텍스트로 직관적으로 선택)
selected_menu = st.selectbox("메뉴를 선택해 주세요:", menu)

# 수량 선택 (최소 1개, 최대 10개)
count = st.number_input("수량을 입력하세요:", min_value=1, max_value=10, value=1, step=1)

# 선택한 메뉴의 인덱스(번호) 찾기
idx = menu.index(selected_menu)
total_price = count * price[idx]

st.markdown("---")

# 3. 주문 결과 출력 및 결제 버튼
if st.button("💳 결제하기", type="primary"):
    st.success(f"🎉 선택하신 메뉴는 **{selected_menu} {count}잔**입니다.")
    st.metric(label="총 결제 금액", value=f"{total_price:,} 원")
    st.balloons() # 축하 풍선 애니메이션 효과
    
    st.markdown("### msgb 카페를 이용해주셔서 감사합니다. 🙏")