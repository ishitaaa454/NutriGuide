"""
Quick launcher script for NutriGuide AI Streamlit app.
"""

import subprocess
import sys
import os

def main():
    """Launch the Streamlit app."""
    app_path = os.path.join(os.path.dirname(__file__), "ui", "app_streamlit.py")
    
    if not os.path.exists(app_path):
        print(f"Error: App file not found at {app_path}")
        sys.exit(1)
    
    print("🚀 Starting NutriGuide AI...")
    print("📱 The app will open in your browser automatically.")
    print("🛑 Press Ctrl+C to stop the server.\n")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", app_path])
    except KeyboardInterrupt:
        print("\n\n👋 Thanks for using NutriGuide AI!")

if __name__ == "__main__":
    main()
