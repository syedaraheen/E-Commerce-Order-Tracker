"""
Setup script for E-Commerce Order Tracker
Helps users set up the application quickly
"""

import os
import sys
import subprocess


def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'pandas', 'tabulate', 'google-generativeai', 
        'python-dotenv', 'sqlite3'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            if package == 'sqlite3':
                import sqlite3
            else:
                __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\nInstalling missing packages...")
        
        try:
            subprocess.check_call([sys.executable, '-m', 'pip', 'install'] + missing_packages)
            print("✅ All packages installed successfully!")
        except subprocess.CalledProcessError:
            print("❌ Failed to install packages. Please install manually:")
            print(f"   pip install {' '.join(missing_packages)}")
            return False
    
    return True


def setup_environment():
    """Set up environment variables"""
    env_file = '.env'
    
    if os.path.exists(env_file):
        print(f"✅ Environment file {env_file} already exists")
        return True
    
    print("🔧 Setting up environment file...")
    
    api_key = input("Enter your Gemini API key (get it from https://makersuite.google.com/app/apikey): ").strip()
    
    if not api_key:
        print("❌ API key is required. Please run setup again with a valid key.")
        return False
    
    env_content = f"""# E-Commerce Order Tracker Configuration
GEMINI_API_KEY={api_key}
DATABASE_PATH=ecommerce_tracker.db
CACHE_SIZE=100
APP_NAME=E-Commerce Order Tracker
APP_VERSION=1.0.0
"""
    
    try:
        with open(env_file, 'w') as f:
            f.write(env_content)
        print(f"✅ Environment file {env_file} created successfully!")
        return True
    except Exception as e:
        print(f"❌ Failed to create environment file: {e}")
        return False


def load_sample_data():
    """Load sample data into the database"""
    print("📊 Loading sample data...")
    
    try:
        from load_data import load_all_data
        load_all_data()
        return True
    except Exception as e:
        print(f"❌ Failed to load sample data: {e}")
        return False


def main():
    """Main setup function"""
    print("🛒 E-Commerce Order Tracker Setup")
    print("=" * 40)
    
    # Check dependencies
    if not check_dependencies():
        print("❌ Setup failed due to missing dependencies")
        return False
    
    # Setup environment
    if not setup_environment():
        print("❌ Setup failed due to environment configuration")
        return False
    
    # Load sample data
    if not load_sample_data():
        print("❌ Setup failed due to data loading issues")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Run: python cli_interface.py")
    print("2. Try asking: 'Show me the top 5 products by sales'")
    print("3. Type 'help' for more commands")
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)