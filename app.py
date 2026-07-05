import streamlit as st

from PIL import Image

from modules.ocr import extract_text
from modules.scam import detect_scam
from modules.speech import text_to_speech
from modules.deep_model import predict_scam
from modules.risk_engine import analyze_message
from modules.categories import detect_category
from modules.statistics import message_statistics
from modules.report_generator import generate_report
from modules.history import save_history
from modules.translations import translations


st.set_page_config(
    page_title="TrustAssist AI Lite",
    page_icon="🛡️",
    layout="wide"
)



# ---------- CSS ----------

st.markdown("""
<style>

.hero{
padding:35px;
border-radius:18px;
background:linear-gradient(135deg,#0f172a,#1e3a8a,#2563eb);
color:white;
text-align:center;
box-shadow:0px 10px 25px rgba(0,0,0,0.3);
}

.metric-card{
background:#f8fafc;
padding:15px;
border-radius:15px;
border-left:6px solid #2563eb;
box-shadow:0px 3px 10px rgba(0,0,0,.1);
}

.summary-card{
background:#eef6ff;
padding:18px;
border-radius:15px;
border:1px solid #dbeafe;
}

.footer{
text-align:center;
color:gray;
font-size:14px;
margin-top:40px;
}

</style>
""",unsafe_allow_html=True)

# ---------- HEADER ----------


st.markdown("""

<div class="hero">

<h1>🛡 TrustAssist AI Pro</h1>

<h3>AI Powered Multimodal Cybersecurity Assistant</h3>

<p>

Deep Learning • OCR • Explainable AI • Accessibility

</p>

</div>

""",unsafe_allow_html=True)



st.write("")



# ---------- FEATURES ----------


c1,c2,c3 = st.columns(3)


with c1:

    st.info(
    "🔍\n\nImage Scam Scan"
    )


with c2:

    st.success(
    "🤖\n\nAI Risk Analysis"
    )


with c3:

    st.warning(
    "🔊\n\nVoice Accessibility"
    )



st.divider()



# ---------- SIDEBAR ----------


with st.sidebar:


    st.header("🛡️ Security Center")
    st.header(" Language")

    language = st.selectbox(
       "Choose Language",
      [
        "English",
        "हिन्दी"
      ]
    )
    T = translations[language]
    st.divider()


    option = st.radio(

        "Select Mode",

        [
            "Image Scanner",
            "Message Scanner"
        ]

    )
    st.divider()

    if st.button("📜 View Analysis History"):

     import pandas as pd

     try:
        history = pd.read_csv("analysis_history.csv")

        st.subheader("📜 Analysis History")

        st.dataframe(
            history,
            use_container_width=True
        )

     except FileNotFoundError:

        st.warning("No history available.")

    st.write("")

    st.caption(
    "Analyze suspicious content safely"
    )


    st.write("")

    st.caption(
        "Analyze suspicious content safely"
    )



# ==================================================
# IMAGE SCAN
# ==================================================



if option=="Image Scanner":


    st.subheader(
        "📸 Upload Suspicious Screenshot"
    )


    file = st.file_uploader(

        "Choose image",

        type=[
            "png",
            "jpg",
            "jpeg"
        ]

    )



    if file:


        image=Image.open(file)



        st.image(

            image,

            width=450

        )



        with st.spinner(
            "Extracting text..."
        ):


            text=extract_text(image)



        st.subheader(
            "📝 Extracted Message"
        )


        st.write(text)



        if text.strip():


            with st.spinner(
                "AI analysing..."
            ):


                status, ai_score = predict_scam(text)
                
                level, final_score, features = analyze_message(
                   text,
                   ai_score
                )
                category = detect_category(text)
                stats = message_statistics(text)
                st.markdown("## 📋 Executive Security Summary")
                st.info(

                    f"""

                    **Overall Threat Level**

                    {level}

                    ---

                    **Threat Category**

                    {category}

                    ---

                    **AI Prediction**

                    {status}

                    ---

                    **Final Risk Score**

                    {final_score}%

                  """
                )

                st.divider()

                st.subheader("🤖 AI Security Report")

                if "Scam" in status:
                 st.error(status)
                else:
                 st.success(status)

                st.progress(final_score / 100)

                st.metric(
                     "Threat Probability",
                    f"{final_score}%"
                )

                st.write("### Threat Level")

                if "LOW" in level:
                 st.success(level)

                elif "MEDIUM" in level:
                 st.warning(level)

                else:
                 st.error(level)
                
                st.subheader("📂 Scam Category")

                st.info(category)
                
                st.write("### Why did AI think this?")

                if features:

                 for feature in features:

                  st.write(feature)

                else:

                 st.write("No suspicious indicators detected.")

                

                
                st.subheader("🛡 AI Recommendation")

                if final_score >= 70:
    
                    recommendation = """
                                • Do NOT click unknown links

                                • Never share OTP or PIN

                                • Verify using the official website

                                • Contact customer support before making payments
                                """

                    st.error(recommendation)

                elif final_score >= 30:

                     recommendation = """
                                • Verify sender identity

                                • Double-check URLs

                                • Avoid making payments without verification
                                """

                     st.warning(recommendation)

                else:

                     recommendation = """
                                 • Message appears safe

                                 • Continue following standard cyber safety practices
                                """

                     st.success(recommendation)
                     
                # ================= PDF REPORT =================

                report = generate_report(
                    text,
                    status,
                    level,
                    category,
                    final_score,
                    features,
                    recommendation
                )
                save_history(
                    text,
                    category,
                    final_score,
                    status
                )

                with open(report, "rb") as pdf:

                 st.download_button(
                 label="📄 Download AI Security Report",
                 data=pdf,
                 file_name="Security_Report.pdf",
                 mime="application/pdf"
                )
                 
                     
                st.subheader("📊 Message Statistics")

                col1,col2,col3,col4=st.columns(4)

                with col1:
                 st.metric(
                        "🤖 AI Engine",
                        "DistilBERT"
                    )

                with col2:
                 st.metric(
                    "📸 OCR",
                    "EasyOCR"
                )

                with col3:
                 st.metric(
                    "🗣 Accessibility",
                    "Enabled"
                )

                with col4:
                 st.metric(
                    "🛡 Security",
                    "Hybrid AI"
                )

                if st.button("🔊 Read Security Report"):
                 text_to_speech(
                 f"{status}. Threat level is {level}. Overall risk score is {final_score} percent."
                )


                



# ==================================================
# TEXT SCAN
# ==================================================



else:


    st.subheader(
        "💬 Analyze Message"
    )



    text=st.text_area(

        "Paste suspicious message",

        height=180

    )



    if st.button(
        "🚀 Start AI Analysis"
    ):



        if text.strip()=="":


            st.warning(
                "Enter a message first"
            )


        else:


            with st.spinner(
                "Running AI model..."
            ):


                status, ai_score = predict_scam(text)
                
                category = detect_category(text)
                
                stats = message_statistics(text)

                level, final_score, features = analyze_message(
                     text,
                     ai_score
                    )


            st.divider()



            if "Scam" in status:


                st.error(
                    status
                )


            else:


                st.success(
                    status
                )

            st.subheader("🤖 AI Security Report")

            st.progress(
             (final_score)/100
             )

            st.metric(
             "Threat Probability",
               f"{final_score}%"
             )

            st.subheader("🚦 Threat Level")

            if "LOW" in level:
              st.success(level)

            elif "MEDIUM" in level:
             st.warning(level)

            else:
              st.error(level)
            
            st.subheader("📂 Scam Category")

            st.info(category)



            _,_,words=detect_scam(text)



            st.subheader(
                "⚠️ Detected Risk Factors"
            )
            st.subheader("🤖 AI Security Analysis")

            if features:
             for feature in features:
              st.write(feature)
            else:
              st.success("No suspicious indicators detected.")


            
            st.subheader("🛡 AI Recommendation")

            if final_score >= 70:

                 recommendation = """
                          • Do NOT click unknown links

                          • Never share OTP or PIN

                          • Verify using the official website

                          • Contact customer support before making payments
                          """

                 st.error(recommendation)

            elif final_score >= 30:

                recommendation = """
                        • Verify sender identity

                        • Double-check URLs

                        • Avoid making payments without verification
                        """

                st.warning(recommendation)

            else:

                recommendation = """
                       • Message appears safe

                       • Continue following standard cyber safety practices
                       """

                st.success(recommendation)
                
                
            report = generate_report(
                   text,
                   status,
                   level,
                   category,
                   final_score,
                   features,
                   recommendation
                )
            save_history(
                   text,
                   category,
                   final_score,
                   status
                )

            with open(report, "rb") as pdf:

             st.download_button(
                  label="📄 Download AI Security Report",
                  data=pdf,
                  file_name="Security_Report.pdf",
                  mime="application/pdf"
                )



            if st.button(
                "🔊 Listen Result"
            ):


               text_to_speech(
                f"{status}. Threat level is {level}. Risk score is {final_score} percent. Please stay alert and avoid sharing OTP, passwords or banking details."
                )