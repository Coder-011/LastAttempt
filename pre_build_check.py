import sys
import os
import subprocess
import re

def check_java():
    print("Checking Java version...")
    try:
        output = subprocess.check_output(["java", "-version"], stderr=subprocess.STDOUT).decode()
        version_match = re.search(r'version "(\d+)', output)
        if version_match:
            version = int(version_match.group(1))
            if version < 17:
                print(f"❌ Java version {version} is too old. Java 17+ is required.")
                return False
            print(f"✅ Java version {version} detected.")
            return True
        else:
            # Check for newer format (e.g. openjdk 17.0.x)
            version_match = re.search(r'openjdk (\d+)', output)
            if version_match:
                version = int(version_match.group(1))
                if version < 17:
                    print(f"❌ Java version {version} is too old. Java 17+ is required.")
                    return False
                print(f"✅ Java version {version} detected.")
                return True
            print("⚠️ Could not determine Java version from output. Assuming OK if Java is present.")
            return True
    except Exception as e:
        print(f"❌ Java not found or error checking version: {e}")
        return False

def check_requirements():
    print("Checking buildozer_requirements.txt...")
    if not os.path.exists("buildozer_requirements.txt"):
        print("❌ buildozer_requirements.txt not found.")
        return False
    
    with open("buildozer_requirements.txt", "r") as f:
        reqs = f.read()
        print("✅ buildozer_requirements.txt found.")
        print(f"Pinned versions:\n{reqs}")
    return True

def validate_spec():
    print("Validating buildozer.spec...")
    if not os.path.exists("buildozer.spec"):
        print("❌ buildozer.spec not found.")
        return False
    
    with open("buildozer.spec", "r") as f:
        content = f.read()
        
    checks = {
        "android.api = 34": "Android API level",
        "android.sdk = 34": "Android SDK level",
        "android.ndk = 25c": "Android NDK version",
        "kivymd==0.104.2": "KivyMD pinned version"
    }
    
    all_passed = True
    for key, label in checks.items():
        if key in content:
            print(f"✅ {label} correctly set ({key}).")
        else:
            print(f"⚠️ {label} might not be set correctly. Expected '{key}'.")
            all_passed = False
            
    return all_passed

def main():
    print("--- Pre-Build Validation Script ---")
    java_ok = check_java()
    reqs_ok = check_requirements()
    spec_ok = validate_spec()
    
    print("\n--- Summary ---")
    if java_ok and reqs_ok and spec_ok:
        print("🚀 Environment looks good! Proceeding with build.")
        sys.exit(0)
    else:
        print("⚠️ Some issues were found. You might want to fix them before building.")
        # We don't necessarily exit with 1 if it's just warnings, but if Java is missing we should.
        if not java_ok:
            sys.exit(1)
        sys.exit(0)

if __name__ == "__main__":
    main()
