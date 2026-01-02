@echo off
echo Installing AI Translator App Dependencies...
echo.
echo Installing Python packages...
pip install streamlit
pip install python-dotenv
pip install langdetect
pip install PyPDF2
pip install groq
pip install googletrans==3.1.0a0
echo.
echo Installation completed!
echo.
echo To run the app, use: run.bat
echo Or manually: python -m streamlit run app.py
pause