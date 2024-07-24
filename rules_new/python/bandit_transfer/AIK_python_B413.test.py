# ruleid: AIK_python_B413
from Crypto.Cipher import AES
# ruleid: AIK_python_B413
from Crypto.Util.py3compat import _copy_bytes, bord
# ruleid: AIK_python_B413
import Crypto.Hash.SHA1

def fetch_user_by_id(user_id: str) -> str:
    return AES(user_id)