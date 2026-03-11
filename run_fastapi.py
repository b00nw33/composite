#!/usr/bin/env python3
"""
FastAPI startup script
"""

import uvicorn
import sys
import os

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    try:
        # Import the app
        from app import app
        
        print("🚀 Starting FastAPI Composite Numbers Math API...")
        print(f"📍 API Documentation: http://localhost:8080/docs")
        print(f"📍 Frontend: http://localhost:8080/frontend")
        print(f"📍 Health Check: http://localhost:8080/")
        print()
        
        # Run the application
        uvicorn.run(
            "app:app",
            host="0.0.0.0",
            port=8080,
            reload=True,
            log_level="info"
        )
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("💡 Make sure FastAPI and its dependencies are installed:")
        print("   pip install fastapi uvicorn[standard] python-multipart")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)