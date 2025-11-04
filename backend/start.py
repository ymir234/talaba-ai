#!/usr/bin/env python3
"""
Talaba-AI Backend Startup Script
Python 3.13+ uchun moslashtirilgan zamonaviy backend server.
"""

import os
import sys
import asyncio
import logging
from pathlib import Path
from typing import Optional

# Add backend directory to Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

try:
    from main import app
    import uvicorn
    from dotenv import load_dotenv
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Install dependencies: pip install -r requirements.txt")
    sys.exit(1)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

def check_environment() -> bool:
    """Check if environment is properly configured"""
    # Load environment variables
    env_file = backend_dir / ".env"
    if env_file.exists():
        load_dotenv(env_file)
        logger.info("✅ Environment variables loaded from .env file")
    
    # Check Python version
    python_version = sys.version_info
    if python_version.major < 3 or (python_version.major == 3 and python_version.minor < 9):
        logger.error(f"❌ Python 3.9+ required, found {python_version.major}.{python_version.minor}")
        return False
    
    logger.info(f"🐍 Python {python_version.major}.{python_version.minor}.{python_version.micro}")
    return True

def install_dependencies() -> bool:
    """Install required dependencies"""
    try:
        import subprocess
        
        # Check if pip is available
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      check=True, capture_output=True)
        
        # Install dependencies
        logger.info("📦 Installing dependencies...")
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], cwd=backend_dir)
        
        if result.returncode == 0:
            logger.info("✅ Dependencies installed successfully")
            return True
        else:
            logger.error("❌ Failed to install dependencies")
            return False
            
    except Exception as e:
        logger.error(f"❌ Error installing dependencies: {e}")
        return False

async def verify_api_health() -> bool:
    """Verify API is working correctly"""
    try:
        import httpx
        
        async with httpx.AsyncClient() as client:
            response = await client.get("http://localhost:5000/api/health", timeout=10.0)
            
            if response.status_code == 200:
                data = response.json()
                logger.info(f"✅ API Health: {data}")
                return True
            else:
                logger.error(f"❌ API Health check failed: {response.status_code}")
                return False
                
    except Exception as e:
        logger.error(f"❌ API Health check error: {e}")
        return False

def main():
    """Main application startup"""
    logger.info("🚀 Starting Talaba-AI Backend...")
    
    # Check environment
    if not check_environment():
        sys.exit(1)
    
    # Install dependencies if needed
    if not Path(backend_dir / "main.py").exists():
        logger.error("❌ main.py not found")
        sys.exit(1)
    
    # Start server
    try:
        config = uvicorn.Config(
            app,
            host="0.0.0.0",
            port=5000,
            log_level="info",
            reload=True,
            access_log=True
        )
        
        server = uvicorn.Server(config)
        
        logger.info("🌐 Starting server on http://localhost:5000")
        logger.info("📖 API Documentation: http://localhost:5000/api/docs")
        logger.info("🔄 Swagger UI: http://localhost:5000/api/redoc")
        logger.info("❤️  Health Check: http://localhost:5000/api/health")
        
        # Run server
        server.run()
        
    except KeyboardInterrupt:
        logger.info("🛑 Server stopped by user")
    except Exception as e:
        logger.error(f"❌ Server error: {e}")
        sys.exit(1)
    finally:
        logger.info("👋 Talaba-AI Backend stopped")

if __name__ == "__main__":
    main()