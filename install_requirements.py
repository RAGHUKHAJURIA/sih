#!/usr/bin/env python3
"""
Installation script for DRDO Interview Simulator
Run this first to install all dependencies
"""

import subprocess
import sys

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✓ Successfully installed {package}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install {package}: {e}")
        return False

def main():
    print("🚀 Installing dependencies for DRDO Interview Simulator...")
    
    # Core packages
    packages = [
        "tf-keras",  # Fix for Keras 3 compatibility
        "torch",
        "torchvision", 
        "transformers==4.36.2",  # Specific version for stability
        "datasets",
        "peft",
        "trl==0.7.4",  # Specific version
        "accelerate",
        "sentence-transformers",
        "gradio",
        "numpy",
        "scipy"
    ]
    
    # Audio/Video packages
    audio_video_packages = [
        "librosa",
        "soundfile", 
        "opencv-python",
        "deepface"
    ]
    
    # Optional packages (won't stop if these fail)
    optional_packages = [
        "bitsandbytes==0.43.1"  # Only works with CUDA
    ]
    
    failed_packages = []
    
    # Install core packages
    print("\n📦 Installing core packages...")
    for package in packages:
        if not install_package(package):
            failed_packages.append(package)
    
    # Install audio/video packages
    print("\n🎵 Installing audio/video packages...")
    for package in audio_video_packages:
        if not install_package(package):
            failed_packages.append(package)
    
    # Install optional packages
    print("\n⚡ Installing optional packages...")
    for package in optional_packages:
        install_package(package)  # Don't track failures for optional
    
    # Summary
    print("\n" + "="*50)
    if not failed_packages:
        print("🎉 All packages installed successfully!")
        print("You can now run the interview simulator.")
    else:
        print("⚠️  Some packages failed to install:")
        for package in failed_packages:
            print(f"   - {package}")
        print("\nThe simulator may still work with reduced functionality.")
    
    print("\n🔧 If you encounter issues:")
    print("1. Make sure you have Python 3.8+ installed")
    print("2. Update pip: python -m pip install --upgrade pip")
    print("3. For GPU support, install CUDA toolkit")
    print("4. Run: pip install tf-keras (fixes Keras 3 issues)")

if __name__ == "__main__":
    main()