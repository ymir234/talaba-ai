#!/usr/bin/env python3
"""
Talaba-AI Frontend qisqa start script
"""

import sys
import subprocess
import os
from pathlib import Path

def main():
    print("🎨 Talaba-AI Frontend starting...")
    
    frontend_dir = Path(__file__).parent / "frontend"
    os.chdir(frontend_dir)
    
    # Install dependencies if needed
    try:
        with open("package.json") as f:
            if "vue" in f.read():
                print("✅ Package.json found")
            else:
                print("❌ Invalid package.json")
                return
    except FileNotFoundError:
        print("❌ package.json not found")
        return
    
    # Check if node_modules exists
    if not Path("node_modules").exists():
        print("📦 Installing npm dependencies...")
        subprocess.run([sys.executable, "-m", "npm", "install"])
    
    # Start dev server
    try:
        subprocess.run([sys.executable, "-m", "npm", "run", "dev"])
    except KeyboardInterrupt:
        print("👋 Frontend stopped")

if __name__ == "__main__":
    main()