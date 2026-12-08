import streamlit as st
from pypdf import PdfReader
import re
from collections import Counter

st.set_page_config(page_title="IT Smart Assistant", page_icon="💡", layout="wide")
st.title("💡 IT Smart Assistant")
st.caption("مساعدك الذكي لدراسة تقنية المعلومات | Your IT study assistant")

language = st.sidebar.selectbox("لغة الواجهة / Interface language", ["العربية", "English"])
ar = language == "العربية"
def T(a, e): return a if ar else e

st.header(T("ارفع محاضرتك بصيغة PDF", "Upload your lecture PDF"))
file = st.file_uploader(T("اختر ملف PDF", "Choose a PDF file"), type=["pdf"])

if file:
    try:
        reader = PdfReader(file)
        pages = [{"number": i + 1, "text": p.extract_text() or ""} for i, p in enumerate(reader.pages)]
        st.success(T(f"تم تحميل {len(pages)} صفحة", f"Loaded {len(pages)} pages"))
        text = "\n".join(p["text"] for p in pages)

        search_tab, summary_tab, review_tab, read_tab = st.tabs([
            T("البحث", "Search"), T("التلخيص", "Summary"),
            T("المراجعة", "Review"), T("قراءة الصفحات", "Read pages")
        ])

        with search_tab:
            q = st.text_input(T("ابحث في المحاضرة", "Search the lecture"))
            if q:
                found = 0
                for p in pages:
                    for m in re.finditer(re.escape(q), p["text"], re.IGNORECASE):
                        found += 1
                        start, end = max(0, m.start()-120), min(len(p["text"]), m.end()+200)
                        with st.expander(T(f"الصفحة {p['number']}", f"Page {p['number']}")):
                            st.write(p["text"][start:end].replace("\n", " "))
                st.info(T(f"عدد النتائج: {found}", f"Matches: {found}"))

        with summary_tab:
            st.subheader(T("ملخص أولي للمحاضرة", "Initial lecture summary"))
            sentences = [s.strip() for s in re.split(r"(?<=[.!؟])\s+|\n+", text) if len(s.strip()) > 45]
            freq = Counter(w for w in re.findall(r"\w+", text.lower()) if len(w) > 3)
            ranked = sorted(sentences, key=lambda s: sum(freq[w] for w in re.findall(r"\w+", s.lower())) / max(1, len(s.split())), reverse=True)
            if ranked:
                st.warning(T("ملخص آلي أولي يعتمد على النص المستخرج، وليس ملخصًا مولدًا بنموذج ذكاء اصطناعي.", "This is an extractive summary, not an AI-generated summary."))
                for s in ranked[:8]: st.write("• " + s)
            else:
                st.warning(T("لم يتم استخراج نص واضح. قد يكون الملف مصورًا.", "No selectable text found. The PDF may be scanned."))

        with review_tab:
            st.subheader(T("أسئلة للمراجعة", "Review prompts"))
            for i, p in enumerate([p for p in pages if p["text"].strip()][:10], 1):
                st.write(f"{i}. " + T(f"اشرح الفكرة الرئيسية في الصفحة {p['number']}.", f"Explain the main idea on page {p['number']}."))
                with st.expander(T("عرض مقتطف من الصفحة", "Show page excerpt")):
                    st.write(p["text"][:500])

        with read_tab:
            nums = [p["number"] for p in pages]
            n = st.selectbox(T("اختر الصفحة", "Choose page"), nums)
            st.text_area(T("محتوى الصفحة", "Page content"), pages[n-1]["text"], height=400)

        if not text.strip():
            st.warning(T("لم يظهر نص قابل للاستخراج. الملفات المصورة تحتاج إلى OCR، غير متوفر في هذه النسخة.", "No extractable text. Image-only PDFs require OCR, not included in this version."))
    except Exception as e:
        st.error(T(f"تعذر فتح الملف: {e}", f"Could not read PDF: {e}"))
else:
    st.info(T("بعد رفع PDF ستظهر أدوات البحث والتلخيص والمراجعة.", "Search, summary, and review tools appear after uploading a PDF."))

st.caption("IT Smart Assistant • Prototype")
