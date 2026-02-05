try:
    from app.core.security import get_password_hash, create_access_token
    import datetime
    
    password = "testpassword123"
    print(f"Hashing password: {password}")
    hashed = get_password_hash(password)
    print(f"Hashed password: {hashed}")
    
    token_data = {"sub": "testuser"}
    print(f"Creating token for: {token_data}")
    token = create_access_token(token_data)
    print(f"Token created: {token}")
    
    print("Security checks passed!")
except ImportError as e:
    print(f"Import Error: {e}")
except Exception as e:
    print(f"Error during security test: {e}")
    import traceback
    traceback.print_exc()
