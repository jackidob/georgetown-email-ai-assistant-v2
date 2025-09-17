#!/usr/bin/env python3
"""
Georgetown Email AI Assistant - Setup Script
Helps users get started quickly
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required. Current version:", sys.version)
        return False
    print(f"✅ Python {sys.version.split()[0]} detected")
    return True

def setup_virtual_environment():
    """Create and activate virtual environment"""
    venv_path = Path(".venv")
    
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return True
    
    print("📦 Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", ".venv"], check=True)
        print("✅ Virtual environment created")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False

def install_dependencies():
    """Install required packages"""
    print("📦 Installing dependencies...")
    
    # Determine the correct pip command
    if os.name == 'nt':  # Windows
        pip_cmd = ".venv\\Scripts\\pip"
    else:  # Unix/Linux/macOS
        pip_cmd = ".venv/bin/pip"
    
    try:
        subprocess.run([pip_cmd, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def check_credentials():
    """Check if credentials.json exists"""
    if Path("credentials.json").exists():
        print("✅ credentials.json found")
        return True
    else:
        print("⚠️  credentials.json not found")
        print("   Please follow the Gmail setup instructions in README.md")
        return False

def run_demo():
    """Run the demo to show functionality"""
    print("\n🎬 Running demo...")
    
    # Determine the correct python command
    if os.name == 'nt':  # Windows
        python_cmd = ".venv\\Scripts\\python"
    else:  # Unix/Linux/macOS
        python_cmd = ".venv/bin/python"
    
    try:
        subprocess.run([python_cmd, "demo.py"], check=True)
        return True
    except subprocess.CalledProcessError:
        print("❌ Demo failed to run")
        return False

def main():
    """Main setup function"""
    print("🎓 Georgetown Email AI Assistant - Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Setup virtual environment
    if not setup_virtual_environment():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Check credentials
    check_credentials()
    
    # Run demo
    if run_demo():
        print("\n🎉 Setup complete!")
        print("\nNext steps:")
        print("1. Set up Gmail credentials (see README.md)")
        print("2. Run: python cli.py auth")
        print("3. Run: python cli.py digest")
        print("4. Run: python cli.py draft")
    else:
        print("\n⚠️  Setup completed with warnings")
        print("Check the error messages above for details")

if __name__ == "__main__":
    main()
