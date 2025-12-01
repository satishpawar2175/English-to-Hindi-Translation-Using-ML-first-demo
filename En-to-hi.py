import streamlit as st


from transformers import pipeline


st.set_page_config(

page_title="Translator",

page_icon=": robot:",

layout="wide"
)

st.header("English to Hindi Translation Using ML")

languages = {

"hi": "Hindi",

"en": "English",

}

source_lang, target_lang=st.columns(2)

with source_lang:

    src_lang_code=st.selectbox("Translate from", list(languages.keys()))

with target_lang:

    tgt_lang_code = st.selectbox("Translation to", list(languages.keys()))

model_options = {

"en-hi": "Helsinki-NLP/opus-mt-en-hi",

"hi-en": "Helsinki-NLP/opus-mt-hi-en",

}

model_key = f"{src_lang_code}-{tgt_lang_code}"
option_llm = model_options.get(model_key, "")

query = st.text_area(


label=f"Your input text ({languages [src_lang_code]} to {languages [tgt_lang_code]})",

placeholder='Enter text to translate',

key='question_text'
)

if st.button("Translate"):

    if query and len(query) >1:

        try:

           with st.spinner(text="In progress..."):

               translator = pipeline("translation", model=option_llm)

               output=translator (query) [0] ['translation_text']

           height = min(2 *len(output), 240)

           st.text_area(

                label='Translation',

                value=output,

                height=height,

            )

        except Exception as e:

            st.error(f"Sorry: cannot translate! {e}")   

#streamlit run "C:\Users\91636\OneDrive\Desktop\3PD23CS134\English to Hindi Translation Using ML first demo.py"
