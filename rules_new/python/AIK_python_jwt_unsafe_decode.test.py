import jwt

secret_key = "your-256-bit-secret"
token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.sflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"

try:
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, algorithms=["none"])
    
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, algorithms=["HS256", "none"])
    
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, algorithms=["none", "HS256"])
    
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, algorithms=["HS256"], options={"verify_signature": False})
    
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, algorithms=["none"], options={"verify_signature": False})
    
    # ok: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, algorithms=["HS256"])
    
    # ok: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token, secret_key, ["HS256"])
    
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token.get("id_token"), None, False)
    
    # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token.get("id_token"), None, verify=False)
    
     # ruleid: AIK_python_jwt_unsafe_decode
    decoded_token = jwt.decode(token.get("id_token"), verify=False)
    print("Decoded JWT:", decoded_token)

except jwt.ExpiredSignatureError:
    print("Token has expired.")
except jwt.InvalidTokenError:
    print("Invalid token.")