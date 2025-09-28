import shutil
import subprocess
import time
import requests

def check_ollama_installed():
    path = shutil.which("ollama")
    if path:
        print(f"Ollama found at {path}")
        return True
    else:
        print("Ollama not found")
        return False

def install_ollama():
    try:
        print("Installing Ollama using winget...")
        subprocess.run(["winget", "install", "-e", "--id", "Ollama.Ollama"], check=True)
        print("Ollama installed successfully")
    except Exception as e:
        print("Automatic installation failed:", e)
        print("Please install Ollama manually from https://ollama.com/download")

def start_ollama_if_needed():
    url = "http://127.0.0.1:11434/v1/chat/completions"
    try:
        requests.get(url, timeout=2)
        print("Ollama is already running")
    except requests.exceptions.RequestException:
        print("Starting Ollama service...")
        subprocess.Popen(["ollama", "start"])
        print("Waiting 5 seconds for Ollama to start...")
        time.sleep(5)

if __name__ == "__main__":
    if not check_ollama_installed():
        install_ollama()
    start_ollama_if_needed()
    print("Ollama is ready to use!")
