import streamlit as st

# Page Title
st.title("📰 AI-Powered News Intelligence System")

# Text Input
article = st.text_area(
    "Enter News Article",
    height=250
)

# Button
if st.button("Analyze"):

    # Empty Check
    if article.strip() == "":

        st.warning("Please enter article text")

    else:

        text = article.lower()

        # =========================
        # Topic Classification
        # =========================

        st.subheader("📌 Topic Classification")

        if "election" in text or "government" in text:

            topic = "Politics"

        elif "cricket" in text or "football" in text:

            topic = "Sports"

        elif "ai" in text or "technology" in text:

            topic = "Technology"

        else:

            topic = "General News"

        st.success(f"Predicted Topic: {topic}")

        # =========================
        # Summary
        # =========================

        st.subheader("📝 Summary")

        summary = " ".join(article.split()[:40])

        st.write(summary)

        # =========================
        # Misinformation Score
        # =========================

        st.subheader("⚠ Misinformation Risk")

        risk_words = [
            "shocking",
            "breaking",
            "viral",
            "secret"
        ]

        score = 0

        for word in risk_words:

            if word in text:

                score += 1

        risk_score = score / len(risk_words)

        st.write(f"Risk Score: {risk_score:.2f}")

        # Risk Label

        if risk_score < 0.3:

            st.success("Low Risk")

        elif risk_score < 0.6:

            st.warning("Medium Risk")

        else:

            st.error("High Risk")