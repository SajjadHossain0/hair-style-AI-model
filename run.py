import subprocess
import sys

# =========================
# INSTALL CHECK FUNCTION
# =========================
def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# =========================
# REQUIRED PACKAGES
# =========================
required_packages = [
    "streamlit",
    "torch",
    "torchvision",
    "timm",
    "pillow"
]

# =========================
# CHECK + INSTALL
# =========================
for pkg in required_packages:
    try:
        __import__(pkg)
    except ImportError:
        print(f"{pkg} not found. Installing...")
        install(pkg)

print("✅ All dependencies ready!")

# =========================
# RUN STREAMLIT APP
# =========================
subprocess.run(["streamlit", "run", "app.py"])
