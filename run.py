"""
Startup runner for Multi-Agent AI Interview Panel Simulator
Launches the FastAPI backend and opens the web interface in the default browser.
"""
import sys
import os
import time
import webbrowser
import threading
import uvicorn

# Ensure project root is in sys.path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)


def open_browser(url: str):
    """Opens browser after server start delay."""
    time.sleep(1.2)
    print(f"Opening browser at: {url}")
    webbrowser.open(url)


def main():
    host = "127.0.0.1"
    port = 8000
    url = f"http://{host}:{port}/"

    print("=" * 70)
    print("  🚀 Multi-Agent AI Interview Panel Simulator")
    print("  Evidence-First Multi-Agent Deliberation & Debate Engine")
    print("=" * 70)
    print(f"  Server URL : {url}")
    print("  To exit    : Press Ctrl+C")
    print("=" * 70)

    # Launch browser in background thread
    threading.Thread(target=open_browser, args=(url,), daemon=True).start()

    # Run FastAPI app
    uvicorn.run("backend.app:app", host=host, port=port, reload=False, log_level="info")


if __name__ == "__main__":
    main()
