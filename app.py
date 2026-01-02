"""
AI Translator App - Main Application
50-Language Translator powered by AI
Author: Imtiaz - Full Stack Developer
"""

import os
import streamlit as st
from dotenv import load_dotenv

# Import with error handling
try:
    from src.constants import APP_TITLE, APP_ICON, AUTHOR, DESCRIPTION, LANGUAGES, LANG_SET
    from src.translation_service import TranslationService
    from utils.file_processor import extract_text_from_file, format_file_size
    from utils.language_detector import detect_language_name
    from utils.session_manager import (
        initialize_session_state, save_to_history, get_translation_history, 
        clear_translation_history, get_session_stats
    )
    from src.ui_components import (
        render_language_selector, render_translation_mode_selector, 
        render_quality_selector, render_file_uploader, render_text_input_area,
        render_action_buttons, render_translation_output, render_batch_translation_ui,
        render_history_ui, render_sidebar_info, render_footer
    )
    IMPORTS_OK = True
except ImportError as e:
    st.error(f"Import Error: {e}")
    st.error("Please run: pip install -r requirements.txt")
    st.stop()
    IMPORTS_OK = False

# Load environment variables
load_dotenv()

# Initialize session state
initialize_session_state()

# Initialize translation service
def get_translation_service():
    try:
        return TranslationService()
    except Exception as e:
        st.error(f"Translation service error: {e}")
        return None

if 'translation_service' not in st.session_state:
    st.session_state.translation_service = get_translation_service()

translation_service = st.session_state.translation_service

if not translation_service:
    st.error("❌ Translation service failed to initialize")
    st.error("Please install dependencies: pip install groq")
    st.stop()

# Page configuration
st.set_page_config(page_title=APP_TITLE, page_icon=APP_ICON, layout="wide")

# Main title
st.title(f"{APP_ICON} AI Translator App")
st.caption(DESCRIPTION)
st.markdown(f"<p style='text-align: center; color: #667eea; font-weight: bold;'>👨💻 Developed by {AUTHOR}</p>", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.subheader("⚙️ Settings")
    
    # Translation Mode Selection
    translation_mode = render_translation_mode_selector()
    
    # Mode-specific settings
    if translation_mode == "Groq AI (Best Quality)":
        st.write("Enter your Groq API key:")
        user_api_key = st.text_input(
            "🔑 Groq API Key",
            value=os.getenv("GROQ_API_KEY", ""),
            type="password",
            placeholder="Paste your API key here",
            help="Get free API key from https://console.groq.com"
        )
        
        if user_api_key:
            if translation_service.update_groq_key(user_api_key):
                st.success("✅ API key updated!")
            else:
                st.error("❌ Failed to update API key")
        
        if not user_api_key:
            st.warning("⚠️ Enter your Groq API key")
            st.info("Get free key: https://console.groq.com")
    
    elif translation_mode == "Offline Basic (Limited)":
        st.info("🔄 Offline mode active")
        st.warning("⚠️ Limited translations available")
        st.caption("Only basic phrases supported")
    
    # Quality settings
    st.divider()
    st.subheader("⚙️ Advanced Settings")
    if translation_mode == "Groq AI (Best Quality)":
        st.session_state.temperature = render_quality_selector()
    else:
        st.info("Quality settings only available with Groq AI")
        st.session_state.temperature = 0.2
    
    # Statistics and info
    stats = get_session_stats()
    render_sidebar_info(translation_mode, stats)
    
    # Help information
    st.divider()
    if translation_mode == "Groq AI (Best Quality)":
        st.info("💡 **Get API Key:**\n1. Visit console.groq.com\n2. Sign up free\n3. Copy API key\n4. Paste above")
    else:
        st.info("💡 **Offline Mode:**\n1. No internet needed\n2. No API key required\n3. Limited phrases\n4. Always available")
    
    # Developer info
    st.divider()
    st.markdown("""<div style='text-align: center; padding: 10px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white;'>
    <h3 style='margin: 0;'>👨💻 Made by Imtiaz</h3>
    <p style='margin: 5px 0 0 0; font-size: 14px;'>Full Stack Developer</p>
    </div>""", unsafe_allow_html=True)

# Main content tabs
tab1, tab2, tab3 = st.tabs(["🔄 Translate", "📊 Batch Mode", "📜 History"])

# Translation Tab
with tab1:
    # Language selectors
    source_lang, target_lang = render_language_selector("main")
    
    # File upload
    uploaded_file = render_file_uploader()
    
    if uploaded_file:
        col_file1, col_file2 = st.columns([1, 3])
        with col_file1:
            st.info(f"📎 {uploaded_file.name}")
            st.caption(f"Size: {format_file_size(uploaded_file.size)}")
        with col_file2:
            if st.button("🔍 Extract Text from File", type="primary"):
                with st.spinner("Extracting text..."):
                    try:
                        extracted = extract_text_from_file(uploaded_file)
                        st.session_state.input_text = extracted
                        st.success("✅ Text extracted successfully!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Extraction failed: {e}")

    st.divider()
    
    # Text input
    text = render_text_input_area()
    
    # Action buttons
    col_a, col_b, col_d = st.columns([2, 1, 1])
    with col_a:
        go = st.button("🚀 Translate", type="primary", use_container_width=True)
    with col_b:
        clear = st.button("🧹 Clear", use_container_width=True)
    with col_d:
        char_count = len(text) if text else 0
        st.metric("Characters", char_count)

    # Button actions
    if clear:
        if 'clear_text' not in st.session_state:
            st.session_state.clear_text = True
        st.rerun()

    # Language detection
    if text and source_lang == "Auto-detect":
        detected = detect_language_name(text)
        st.info(f"Detected: **{detected}**")

    # Translation
    output = ""
    if go:
        if not text.strip():
            st.warning("Please enter some text to translate.")
        elif target_lang not in LANG_SET:
            st.error("Please select a valid target language.")
        else:
            try:
                with st.spinner("Translating..."):
                    st.write(f"Debug: Using mode {translation_mode}")
                    st.write(f"Debug: Groq client available: {translation_service.groq_client is not None}")
                    output = translation_service.smart_translate(
                        text.strip(),
                        target_lang,
                        None if source_lang == "Auto-detect" else source_lang,
                        translation_mode,
                        st.session_state.temperature
                    )
                    
                    if output:
                        save_to_history(text.strip(), output, source_lang, target_lang)
            except Exception as e:
                st.error(f"Translation failed: {e}")

    # Output display
    render_translation_output(output, target_lang, "main")

# Batch Translation Tab
with tab2:
    batch_text, selected_langs = render_batch_translation_ui()
    
    if st.button("🚀 Translate to All", type="primary"):
        if batch_text.strip() and selected_langs:
            with st.spinner(f"Translating to {len(selected_langs)} languages..."):
                results = {}
                for lang in selected_langs:
                    try:
                        results[lang] = translation_service.smart_translate(
                            batch_text.strip(), 
                            lang, 
                            mode=translation_mode,
                            temperature=st.session_state.temperature
                        )
                    except Exception as e:
                        results[lang] = f"Error: {str(e)}"
                
                st.success(f"✅ Translated to {len(selected_langs)} languages!")
                for lang, trans in results.items():
                    with st.expander(f"🌐 {lang}"):
                        st.text_area(f"{lang} translation", value=trans, height=100, key=f"batch_{lang}")
                        st.download_button(
                            f"💾 Download {lang}",
                            data=trans,
                            file_name=f"translation_{lang.lower().replace(' ', '_')}.txt",
                            key=f"download_{lang}"
                        )

# History Tab
with tab3:
    history = get_translation_history()
    clear_requested = render_history_ui(history)
    
    if clear_requested:
        clear_translation_history()
        st.rerun()

# Footer
render_footer()