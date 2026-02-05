import os
import sys

print(f"Current Directory: {os.getcwd()}")
print(f"Python Path: {sys.path}")

try:
    import app
    print("Successfully imported 'app'")
    from app import main
    print("Successfully imported 'app.main'")
except ImportError as e:
    print(f"Import Error: {e}")
except Exception as e:
    print(f"Other Error: {e}")
