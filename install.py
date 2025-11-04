#!/usr/bin/env python3
"""
Talaba-AI Project Install Script
Barcha dependencies va environmentlarni sozlaydi
"""

import sys
import subprocess
import os
from pathlib import Path

def check_python_version():
    """Python version tekshiruvi"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 9):
        print(f"❌ Python 3.9+ kerak, hozir {version.major}.{version.minor}")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True

def install_backend():
    """Backend dependencies install qilish"""
    backend_dir = Path(__file__).parent / "backend"
    os.chdir(backend_dir)
    
    print("📦 Backend dependencies o'rnatilmoqda...")
    
    # Create virtual environment
    venv_path = backend_dir / "venv"
    if not venv_path.exists():
        subprocess.run([sys.executable, "-m", "venv", "venv"])
    
    # Activate venv and install dependencies
    activate_script = venv_path / "Scripts" / "activate" if sys.platform == "win32" else venv_path / "bin" / "activate"
    if activate_script.exists():
        print("✅ Virtual environment tayyor")
    
    # Install dependencies
    result = subprocess.run([
        sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
    ])
    
    if result.returncode == 0:
        print("✅ Backend dependencies muvaffaqiyatli o'rnatildi")
        return True
    else:
        print("❌ Backend dependencies o'rnatishda xatolik")
        return False

def install_frontend():
    """Frontend dependencies install qilish"""
    frontend_dir = Path(__file__).parent / "frontend"
    os.chdir(frontend_dir)
    
    print("📦 Frontend dependencies o'rnatilmoqda...")
    
    # Check if npm is available
    try:
        subprocess.run(["npm", "--version"], check=True, capture_output=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ npm topilmadi. Node.js va npm o'rnating")
        return False
    
    # Install dependencies
    result = subprocess.run(["npm", "install"])
    
    if result.returncode == 0:
        print("✅ Frontend dependencies muvaffaqiyatli o'rnatildi")
        return True
    else:
        print("❌ Frontend dependencies o'rnatishda xatolik")
        return False

def create_env_files():
    """Environment fayllar yaratish"""
    # Backend .env
    backend_dir = Path(__file__).parent / "backend"
    env_example = backend_dir / ".env.example"
    env_file = backend_dir / ".env"
    
    if not env_file.exists() and env_example.exists():
        with open(env_example) as f:
            content = f.read()
        with open(env_file, "w") as f:
            f.write(content)
        print("✅ Backend .env fayl yaratildi")
    
    # Frontend .env
    frontend_dir = Path(__file__).parent / "frontend"
    env_frontend = frontend_dir / ".env"
    
    if not env_frontend.exists():
        env_content = """# Frontend Environment
VITE_API_BASE_URL=http://localhost:5000
VITE_APP_NAME=Talaba-AI
VITE_APP_VERSION=1.0.0
VITE_DEV_MODE=true
"""
        with open(env_frontend, "w") as f:
            f.write(env_content)
        print("✅ Frontend .env fayl yaratildi")

def main():
    """Asosiy install funksiya"""
    print("🚀 Talaba-AI Project install qilinmoqda...")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install backend
    if not install_backend():
        print("❌ Backend install qilishda xatolik")
        sys.exit(1)
    
    # Install frontend
    if not install_frontend():
        print("❌ Frontend install qilishda xatolik")
        sys.exit(1)
    
    # Create environment files
    create_env_files()
    
    print("\n" + "=" * 50)
    print("🎉 Talaba-AI muvaffaqiyatli o'rnatildi!")
    print("\n📋 Keyingi qadamlar:")
    print("1. Backend: python start-backend.py")
    print("2. Frontend: python start-frontend.py")
    print("3. Sayt: http://localhost:3000")
    print("4. API: http://localhost:5000")
    print("5. Demo foydalanuvchi: student@example.com / istalgan")

if __name__ == "__main__":
    main()