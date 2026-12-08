
import streamlit as st
import requests
import html
from datetime import datetime

# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌍",
    layout="wide"
)

# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>
.stApp {
    background-color: #f5f3ff;
}

.main-title {
    text-align: center;
    color: #6c42c8;
    font-size: 36px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #666;
    font-size: 16px;
}

.stButton button {
    background-color: #7545d6;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stButton button:hover {
    background-color: #5429a8;
    color: white;
}

div[data-testid="stTextArea"] textarea {
    background-color: white;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ==================================================
# LANGUAGE LIST
# ==================================================

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Urdu": "ur",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Japanese": "ja",
    "Korean": "ko",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Turkish": "tr"
}

# ==================================================
# SESSION STATE
# ==================================================

defaults = {
    "logged_in": False,
    "username": "",
    "history": [],
    "favourites": [],
    "translated_text": "",
    "source_text": "",
    "translation_count": 0
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==================================================
# TRANSLATION FUNCTION
# ==================================================

def translate_text(text, source, target):

    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": text,
        "langpair": f"{source}|{target}"
    }

    response = requests.get(
        url,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    if data.get("responseStatus") != 200:
        raise Exception(
            data.get("responseDetails", "Translation failed")
        )

    translated = data["responseData"]["translatedText"]

    return html.unescape(translated)

# ==================================================
# SWAP LANGUAGE CALLBACK
# ==================================================

def swap_languages():

    old_source = st.session_state.source_language
    old_target = st.session_state.target_language

    st.session_state.source_language = old_target
    st.session_state.target_language = old_source

# ==================================================
# LOGIN PAGE
# ==================================================

def login_page():

    st.markdown(
        '<div class="main-title">🌍 AI Language Translator</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Break language barriers with AI</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    left, center, right = st.columns([1, 2, 1])

    with center:

        st.markdown("## Welcome!")

        login_tab, register_tab = st.tabs(
            ["Login", "Create Account"]
        )

        # LOGIN

        with login_tab:

            st.subheader("Login to your account")

            with st.form("login_form"):

                email = st.text_input(
                    "Email Address",
                    placeholder="Enter your email"
                )

                password = st.text_input(
                    "Password",
                    type="password",
                    placeholder="Enter your password"
                )

                login_button = st.form_submit_button(
                    "Login",
                    use_container_width=True
                )

                if login_button:

                    if email.strip() and password:

                        st.session_state.logged_in = True
                        st.session_state.username = email

                        st.success("Login successful!")

                        st.rerun()

                    else:

                        st.error(
                            "Please enter your email and password."
                        )

            with st.expander("Forgot Password?"):

                forgot_email = st.text_input(
                    "Enter your registered email",
                    key="forgot_email"
                )

                if st.button("Reset Password"):

                    if forgot_email.strip():

                        st.info(
                            "Password reset is not connected yet."
                        )

                    else:

                        st.warning("Please enter your email.")

        # REGISTER

        with register_tab:

            st.subheader("Create a new account")

            with st.form("register_form"):

                name = st.text_input("Full Name")

                country_code = st.selectbox(
                    "Country Calling Code",
                    [
                        "+91 India",
                        "+1 USA",
                        "+44 UK",
                        "+61 Australia",
                        "+971 UAE"
                    ]
                )

                phone = st.text_input("Phone Number")

                preferred_language = st.selectbox(
                    "Preferred Language",
                    list(languages.keys())
                )

                new_email = st.text_input(
                    "Email Address",
                    key="register_email"
                )

                new_password = st.text_input(
                    "Create Password",
                    type="password",
                    key="register_password"
                )

                confirm_password = st.text_input(
                    "Confirm Password",
                    type="password"
                )

                register_button = st.form_submit_button(
                    "Create Account",
                    use_container_width=True
                )

                if register_button:

                    if not name or not new_email or not new_password:

                        st.error("Please fill in all required fields.")

                    elif new_password != confirm_password:

                        st.error("Passwords do not match.")

                    else:

                        st.session_state.logged_in = True
                        st.session_state.username = new_email

                        st.success("Account created for this demo!")

                        st.rerun()

# ==================================================
# DASHBOARD
# ==================================================

def dashboard():

    st.sidebar.title("🌍 Translator")

    st.sidebar.write(
        f"Welcome, {st.session_state.username}"
    )

    page = st.sidebar.radio(
        "Navigation",
        [
            "New Chat",
            "Images Library",
            "History",
            "Favourites",
            "Pronunciation Guide",
            "Settings"
        ]
    )

    st.sidebar.divider()

    if st.sidebar.button(
        "🚪 Logout",
        use_container_width=True
    ):

        st.session_state.logged_in = False
        st.session_state.username = ""

        st.rerun()

    # ==================================================
    # NEW CHAT PAGE
    # ==================================================

    if page == "New Chat":

        st.markdown(
            '<div class="main-title">AI Language Translator</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="subtitle">Translate text between languages easily</div>',
            unsafe_allow_html=True
        )

        st.write("")

        col1, col2, col3 = st.columns([5, 1, 5])

        with col1:

            source_language = st.selectbox(
                "Translate From",
                list(languages.keys()),
                index=0,
                key="source_language"
            )

        with col2:

            st.write("")

            st.button(
                "🔄 Swap",
                on_click=swap_languages,
                use_container_width=True
            )

        with col3:

            target_language = st.selectbox(
                "Translate To",
                list(languages.keys()),
                index=1,
                key="target_language"
            )

        st.divider()

        input_col, output_col = st.columns(2)

        # ==================================================
        # INPUT SECTION
        # ==================================================

        with input_col:

            st.subheader("📝 Enter Your Text")

            message = st.text_area(
                "Type or paste your text here",
                height=220,
                key="message_input"
            )

            word_count = len(message.split())

            st.caption(f"Word Count: {word_count}")

            # AUDIO UPLOAD

            voice_file = st.file_uploader(
                "🎤 Upload an audio file",
                type=["mp3", "wav", "m4a"],
                key="audio_upload"
            )

            if voice_file is not None:

                st.audio(voice_file)

                st.info(
                    "Audio playback is available. "
                    "Automatic speech-to-text is not connected yet."
                )

            # IMAGE UPLOAD

            image_file = st.file_uploader(
                "📷 Upload an image",
                type=["png", "jpg", "jpeg"],
                key="image_upload"
            )

            if image_file is not None:

                st.image(
                    image_file,
                    caption="Uploaded Image",
                    use_container_width=True
                )

                st.info(
                    "Image preview is available. "
                    "Automatic text extraction (OCR) is not connected yet."
                )

            # TRANSLATE BUTTON

            translate_button = st.button(
                "🚀 Proceed to Translate",
                use_container_width=True
            )

            if translate_button:

                if not message.strip():

                    st.warning(
                        "Please enter some text to translate."
                    )

                elif source_language == target_language:

                    st.warning(
                        "Please select two different languages."
                    )

                else:

                    try:

                        with st.spinner("Translating your text..."):

                            result = translate_text(
                                message,
                                languages[source_language],
                                languages[target_language]
                            )

                        if not result.strip():

                            st.error(
                                "The translation service returned an empty result. "
                                "Please try again."
                            )

                        else:

                            st.session_state.translated_text = result
                            st.session_state.source_text = message

                            st.session_state.translation_count += 1

                            st.session_state.history.append({

                                "source": source_language,
                                "target": target_language,
                                "original": message,
                                "translated": result,
                                "time": datetime.now().strftime(
                                    "%d-%m-%Y %H:%M"
                                )

                            })

                            st.success("Translation completed!")

                    except requests.exceptions.Timeout:

                        st.error(
                            "The translation service took too long. "
                            "Please try again."
                        )

                    except requests.exceptions.RequestException:

                        st.error(
                            "Could not connect to the translation service. "
                            "Check your internet connection."
                        )

                    except Exception as error:

                        st.error(f"Translation failed: {error}")

        # ==================================================
        # OUTPUT SECTION
        # ==================================================

        with output_col:

            st.subheader("🌐 Translated Text")

            if st.session_state.translated_text:

                st.text_area(
                    "Your translation will appear here",
                    value=st.session_state.translated_text,
                    height=220,
                    disabled=True,
                    key=f"output_box_{st.session_state.translation_count}"
                )

                st.download_button(
                    "⬇️ Download Translation",
                    data=st.session_state.translated_text,
                    file_name="translation.txt",
                    mime="text/plain",
                    use_container_width=True
                )

                if st.button(
                    "⭐ Add to Favourites",
                    use_container_width=True
                ):

                    favourite = {
                        "original": st.session_state.source_text,
                        "translated": st.session_state.translated_text
                    }

                    if favourite not in st.session_state.favourites:

                        st.session_state.favourites.append(favourite)

                        st.success("Added to favourites!")

                    else:

                        st.info("Already in favourites.")

            else:

                st.text_area(
                    "Your translation will appear here",
                    value="",
                    height=220,
                    disabled=True,
                    key="empty_output_box"
                )

    # ==================================================
    # IMAGES LIBRARY
    # ==================================================

    elif page == "Images Library":

        st.title("📷 Images Library")

        st.write("Upload an image to preview it here.")

        library_image = st.file_uploader(
            "Choose an image",
            type=["png", "jpg", "jpeg"],
            key="library_image"
        )

        if library_image:

            st.image(
                library_image,
                caption="Your uploaded image",
                use_container_width=True
            )

    # ==================================================
    # HISTORY
    # ==================================================

    elif page == "History":

        st.title("🕘 Translation History")

        if st.session_state.history:

            for index, item in enumerate(
                reversed(st.session_state.history)
            ):

                with st.expander(
                    f"{item['source']} → {item['target']} | {item['time']}"
                ):

                    st.write("**Original Text:**")

                    st.write(item["original"])

                    st.write("**Translated Text:**")

                    st.write(item["translated"])

            if st.button("Clear History"):

                st.session_state.history = []

                st.success("History cleared.")

                st.rerun()

        else:

            st.info("No translation history available yet.")

    # ==================================================
    # FAVOURITES
    # ==================================================

    elif page == "Favourites":

        st.title("⭐ Favourite Translations")

        if st.session_state.favourites:

            for index, item in enumerate(
                st.session_state.favourites
            ):

                with st.expander(f"Favourite {index + 1}"):

                    st.write("**Original:**")

                    st.write(item["original"])

                    st.write("**Translation:**")

                    st.write(item["translated"])

        else:

            st.info("You have not saved any favourites yet.")

    # ==================================================
    # PRONUNCIATION GUIDE
    # ==================================================

    elif page == "Pronunciation Guide":

        st.title("🔊 Pronunciation Guide")

        st.write("Enter a word or sentence to view it here.")

        pronunciation_text = st.text_input(
            "Enter text"
        )

        if st.button("Show Pronunciation"):

            if pronunciation_text.strip():

                st.write("**Your text:**")

                st.write(pronunciation_text)

                st.info(
                    "Automatic pronunciation and audio playback "
                    "will be added in a future version."
                )

            else:

                st.warning("Please enter some text.")

    # ==================================================
    # SETTINGS
    # ==================================================

    elif page == "Settings":

        st.title("⚙️ Settings")

        st.subheader("Account Information")

        st.write(
            f"Email: {st.session_state.username}"
        )

        st.subheader("Application Information")

        st.write("Application: AI Language Translator")

        st.write("Translation Service: MyMemory API")

        st.write("Interface: Streamlit")

        st.info(
            "This is a demonstration app. "
            "Login, registration, and translation history "
            "are not permanently stored."
        )

# ==================================================
# MAIN APPLICATION
# ==================================================

if st.session_state.logged_in:

    dashboard()

else:

    login_page()
    