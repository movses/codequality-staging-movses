# ruleid: AIK_python_B413
from Crypto.Cipher import AES

def fetch_user_by_id(user_id: str) -> str:
    return AES(user_id)