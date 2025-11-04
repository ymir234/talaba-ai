#!/usr/bin/env python3
"""
Talaba-AI Backend qisqa start script
"""

import sys
import subprocess
import os
from pathlib import Path

def main():
    print("🚀 Talaba-AI Backend starting...")
    
    backend_dir = Path(__file__).parent / "backend"
    os.chdir(backend_dir)
    
    # Install dependencies if needed
    try:
        import fastapi
        print("✅ Dependencies already installed")
    except ImportError:
        print("📦 Installing dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Start server
    try:
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--reload", 
            "--host", "0.0.0.0", 
            "--port", "5000"
        ])
    except KeyboardInterrupt:
        print("👋 Backend stopped")

if __name__ == "__main__":
    main()