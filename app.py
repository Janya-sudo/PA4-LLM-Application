
import streamlit as st
from google import genai
import pandas as pd
import json

st.set_page_config(
    page_title="Japanese Text Analyzer",
    page_icon="🇯🇵",
    layout="wide"
)


st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=M+PLUS+Rounded+1c:wght@400;500;700;800&family=Noto+Sans+Thai:wght@400;600;700&display=swap');

.stApp {
    background-color: #fffaf5;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

/* Main title */
.main-title {
    font-family: 'Mochiy Pop One', sans-serif;
    color: #e65b83;
    font-size: 38px;
    text-align: center;
    text-shadow: 3px 3px 0px #ffe28a;
    margin-bottom: 5px;
}

.subtitle {
    font-family: 'M PLUS Rounded 1c', sans-serif;
    color: #777777;
    text-align: center;
    font-size: 15px;
}

.credit {
    font-family: 'M PLUS Rounded 1c', sans-serif;
    color: #e65b83;
    text-align: center;
    font-weight: bold;
    margin-bottom: 25px;
}

/* Section headings */
.magazine-heading {
    font-family: 'Mochiy Pop One', sans-serif;
    font-size: 23px;
    padding: 12px 16px;
    border-radius: 12px;
    margin-top: 20px;
    margin-bottom: 15px;
}

.vocab-heading {
    background-color: #f8c6d8;
    color: #b83264;
    border-left: 8px solid #e65b83;
}

.grammar-heading {
    background-color: #c9e8f7;
    color: #286c91;
    border-left: 8px solid #54a9d6;
}

/* Text area */
.stTextArea textarea {
    background-color: #ffffff;
    border: 2px solid #f3b5ca;
    border-radius: 12px;
    font-family: 'M PLUS Rounded 1c', sans-serif;
}

/* Buttons */
.stButton > button {
    background-color: #e65b83;
    color: white;
    border: 2px solid #d74370;
    border-radius: 12px;
    font-family: 'M PLUS Rounded 1c', sans-serif;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #ffcf63;
    color: #7b3d4f;
    border-color: #e6a82e;
}

/* Download buttons */
.stDownloadButton > button {
    background-color: #fff0b8;
    color: #795c24;
    border: 2px solid #f0d47d;
    border-radius: 10px;
    font-family: 'M PLUS Rounded 1c', sans-serif;
    font-weight: bold;
}

/* General text */
p, label, input, textarea {
    font-family: 'Noto Sans Thai', 'M PLUS Rounded 1c', sans-serif;
}

/* Small decorative text */
.decoration {
    color: #e6a82e;
    text-align: center;
    font-size: 20px;
    margin: 10px;
}
</style>
""", unsafe_allow_html=True)




st.markdown(
    '<div class="decoration">✦ ⋆｡°✩ 🇯🇵 ✩°｡⋆ ✦</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="main-title">JAPANESE TEXT LAB!</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Discover Japanese words and grammar!</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="credit">♡ Created by Janya ♡</div>',
    unsafe_allow_html=True
)




client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

MODEL = "gemini-3.5-flash-lite"




st.markdown("### ✏️ Let's start!")

text = st.text_area(
    "Enter Japanese text:",
    height=180,
    placeholder="ここに日本語の文章を入力してください..."
)

st.markdown(
    '<div class="decoration">｡ﾟ•┈୨♡୧┈•ﾟ｡</div>',
    unsafe_allow_html=True
)



if st.button("✧ ANALYZE MY JAPANESE ✧", use_container_width=True):

    if text.strip() == "":
        st.warning("Please enter Japanese text first! ♡")

    else:

        

        prompt = f"""
        Please analyze this Japanese text.

        Japanese text:
        {text}

        I want you to analyze the overall difficulty and find important vocabulary and grammar.

        1. Overall Japanese Level:
        - Estimate the overall JLPT level of the entire text.
        - Choose one level: N5, N4, N3, N2, or N1.
        - Explain in Thai why the text belongs to this level.
        - Mention if the text contains grammar or vocabulary from higher levels.

        2. Vocabulary:
        For each important vocabulary, give me:
        - Japanese word
        - reading in hiragana
        - Thai meaning
        - part of speech
        - estimated JLPT level (N5, N4, N3, N2, N1, or Not commonly tested)
        - function in this sentence
        - one example sentence

        3. Grammar:
        For each grammar pattern, give me:
        - grammar pattern
        - meaning in Thai
        - simple explanation in Thai
        - estimated JLPT level (N5, N4, N3, N2, N1, or Not commonly tested)
        - example sentence

        Please only include vocabulary that appears in the original text.
        Keep the explanation easy to understand for a Japanese learner.

        Please return the answer in JSON using this format:

        {{
            "overall_level": {{
                "level": "",
                "explanation_thai": "",
                "higher_level_items": ""
            }},
            "vocabulary": [
                {{
                    "word": "",
                    "reading": "",
                    "meaning_thai": "",
                    "part_of_speech": "",
                    "jlpt_level": "",
                    "function": "",
                    "example": ""
                }}
            ],
            "grammar": [
                {{
                    "pattern": "",
                    "meaning_thai": "",
                    "explanation_thai": "",
                    "jlpt_level": "",
                    "example": ""
                }}
            ]
        }}
        """



        with st.spinner("🌸 Analyzing your Japanese... Please wait! 🌸"):

            try:

                response = client.models.generate_content(
                    model=MODEL,
                    contents=prompt
                )

                result_text = response.text.strip()

                result_text = result_text.replace("```json", "")
                result_text = result_text.replace("```", "")
                result_text = result_text.strip()

                result = json.loads(result_text)

                vocabulary_df = pd.DataFrame(
                    result["vocabulary"]
                )

                grammar_df = pd.DataFrame(
                    result["grammar"]
                )

                
                # Overall Japanese Level

                level_data = result["overall_level"]

                st.markdown(
                    '<div class="magazine-heading vocab-heading">🎯 YOUR JAPANESE LEVEL!</div>',
                    unsafe_allow_html=True
                )

                st.subheader(f"JLPT Level: {level_data['level']}")

                st.write(level_data["explanation_thai"])

                if level_data["higher_level_items"]:
                    st.info(
                        "Higher-level vocabulary or grammar: "
                        + level_data["higher_level_items"]
                    )

                st.markdown(
                    '<div class="magazine-heading vocab-heading">📖 WORD COLLECTION ✦</div>',
                    unsafe_allow_html=True
                )

                if not vocabulary_df.empty:

                    st.dataframe(
                        vocabulary_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    vocabulary_csv = vocabulary_df.to_csv(
                        index=False
                    ).encode("utf-8-sig")

                    st.download_button(
                        "♡ Download Vocabulary CSV",
                        vocabulary_csv,
                        "japanese_vocabulary.csv",
                        "text/csv"
                    )

                else:
                    st.info("No vocabulary was found.")

             

                st.markdown(
                    '<div class="magazine-heading grammar-heading">💫 GRAMMAR CORNER ✦</div>',
                    unsafe_allow_html=True
                )

                if not grammar_df.empty:

                    st.dataframe(
                        grammar_df,
                        use_container_width=True,
                        hide_index=True
                    )

                    grammar_csv = grammar_df.to_csv(
                        index=False
                    ).encode("utf-8-sig")

                    st.download_button(
                        "♡ Download Grammar CSV",
                        grammar_csv,
                        "japanese_grammar.csv",
                        "text/csv"
                    )

                else:
                    st.info("No grammar patterns were found.")

                st.success("Analysis complete! お疲れ様でした ♡")

            except Exception as e:

                st.error("Something went wrong. Please try again.")
                st.write(e)




st.markdown(
    '<div class="decoration">✧･ﾟ: *✧･ﾟ:*  TO BE CONTINUED...  *:･ﾟ✧*:･ﾟ✧</div>',
    unsafe_allow_html=True
)
