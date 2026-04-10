from pyngrok import ngrok
import os

# Start streamlit
os.system("streamlit run app_ui.py &")

# Open public URL
public_url = ngrok.connect(8501)
print("Your Public URL:", public_url)