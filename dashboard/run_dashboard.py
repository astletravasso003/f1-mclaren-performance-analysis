import os
import sys
import subprocess

# Path to your app
app_path = os.path.join(os.path.dirname(__file__), "app.py")

# Run streamlit as a subprocess
subprocess.run([sys.executable, "-m", "streamlit", "run", app_path])
