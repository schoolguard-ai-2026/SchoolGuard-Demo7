import streamlit as st
from google import genai

st.title("🛡️ SchoolGuard AI")

tin_nhan = st.text_area("Nhập tin nhắn cần kiểm tra:")

if st.button("Kiểm tra"):
    if not tin_nhan.strip():
        st.warning("Vui lòng nhập tin nhắn!")
    else:
        try:
            api_key = st.secrets["GEMINI_API_KEY"]
        except Exception:
            api_key = None

        if not api_key:
            st.error("Chưa cấu hình khóa Gemini API!")
        else:
            try:
                client = genai.Client(api_key=api_key)

                prompt = f"""
                Hãy phân tích tin nhắn sau dành cho học sinh THCS:
                {tin_nhan}

                Trả lời bằng tiếng Việt theo 3 nội dung:
                1. Mức độ nguy cơ: THẤP, TRUNG BÌNH hoặc CAO.
                2. Giải thích nguy cơ.
                3. Đề xuất cách xử lý an toàn.
                """

                with st.spinner("Đang phân tích..."):
                    response = client.models.generate_content(
                        model="gemini-3.6-flash",
                        contents=prompt
                    )

                st.subheader("Kết quả phân tích")
                st.write(response.text)

            except Exception as e:
                st.error(f"Mã lỗi: {getattr(e, 'code', 'Không xác định')}")
                st.error("Không thể kết nối Gemini API.")