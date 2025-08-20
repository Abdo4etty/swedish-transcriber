import streamlit as st

st.title("🎧 تفريغ الصوت للغة السويدية")
st.write("هذا تطبيق تجريبي لتفريغ الملفات الصوتية مع احترام قواعد GoTranscript.")

uploaded_file = st.file_uploader("📂 ارفع ملف صوتي (MP3 أو WAV)", type=["mp3", "wav"])

if uploaded_file is not None:
    st.success("✅ الملف ترفع بنجاح! (مرحلة التفريغ غادي نزيدوها من بعد)")
