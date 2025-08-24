#!/usr/bin/env python3
"""
Setup script for AI Model Tasks Collection
Automates the installation and configuration process
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("=" * 60)
    print("🤗 AI Model Tasks Collection - Setup Script")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required!")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def create_virtual_environment():
    """Create and activate virtual environment"""
    venv_name = "ai_tasks_env"
    
    if os.path.exists(venv_name):
        print(f"✅ Virtual environment '{venv_name}' already exists")
        return venv_name
    
    print(f"🔧 Creating virtual environment: {venv_name}")
    try:
        subprocess.run([sys.executable, "-m", "venv", venv_name], check=True)
        print(f"✅ Virtual environment created successfully")
        return venv_name
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return None

def install_dependencies(venv_name):
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    # Determine pip path based on OS
    if os.name == 'nt':  # Windows
        pip_path = os.path.join(venv_name, "Scripts", "pip")
    else:  # Unix/Linux/macOS
        pip_path = os.path.join(venv_name, "bin", "pip")
    
    try:
        subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def setup_environment_file():
    """Set up environment configuration"""
    env_file = ".env"
    env_example = ".env.example"
    
    if os.path.exists(env_file):
        print("✅ Environment file already exists")
        return True
    
    if not os.path.exists(env_example):
        print("❌ .env.example file not found")
        return False
    
    print("🔧 Setting up environment file...")
    try:
        shutil.copy(env_example, env_file)
        print("✅ Environment file created from template")
        print("⚠️  Please edit .env file with your Hugging Face API key")
        return True
    except Exception as e:
        print(f"❌ Failed to create environment file: {e}")
        return False

def verify_setup():
    """Verify the setup was successful"""
    print("🔍 Verifying setup...")
    
    # Check if .env file exists
    if not os.path.exists(".env"):
        print("❌ .env file not found")
        return False
    
    # Check if virtual environment exists
    venv_name = "ai_tasks_env"
    if not os.path.exists(venv_name):
        print("❌ Virtual environment not found")
        return False
    
    print("✅ Setup verification completed")
    return True

def print_next_steps():
    """Print next steps for the user"""
    print("\n" + "=" * 60)
    print("🎉 Setup completed successfully!")
    print("=" * 60)
    print("\n📋 Next steps:")
    print("1. Edit .env file with your Hugging Face API key:")
    print("   - HF_TOKEN: Get from https://huggingface.co/settings/tokens")
    
    print("\n2. Activate virtual environment:")
    if os.name == 'nt':  # Windows
        print("   ai_tasks_env\\Scripts\\activate")
    else:  # Unix/Linux/macOS
        print("   source ai_tasks_env/bin/activate")
    
    print("\n3. Test installation:")
    print("   python -c \"from huggingface_hub import InferenceClient; print('✅ Ready!')\"")
    
    print("\n4. Run your first task:")
    print("   python text_classification.py")
    
    print("\n📚 For more information, see the README file")
    print("🔗 Useful links:")
    print("   - Hugging Face: https://huggingface.co/")
    print("   - Documentation: https://huggingface.co/docs/")
    print("   - Community: https://discuss.huggingface.co/")

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    check_python_version()
    print()
    
    # Create virtual environment
    venv_name = create_virtual_environment()
    if not venv_name:
        sys.exit(1)
    print()
    
    # Install dependencies
    if not install_dependencies(venv_name):
        sys.exit(1)
    print()
    
    # Setup environment file
    if not setup_environment_file():
        sys.exit(1)
    print()
    
    # Verify setup
    if not verify_setup():
        sys.exit(1)
    print()
    
    # Print next steps
    print_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
