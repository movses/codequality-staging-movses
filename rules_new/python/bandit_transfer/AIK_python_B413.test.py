# ruleid: AIK_python_B413
from Crypto.Cipher import AES
# ruleid: AIK_python_B413
from Crypto.Util.py3compat import _copy_bytes, bord
# ruleid: AIK_python_B413
import Crypto.Hash.SHA1
# ruleid: AIK_python_B413
import Crypto.Cipher
# ruleid: AIK_python_B413
import Crypto.Hash
# ruleid: AIK_python_B413
import Crypto.IO
# ruleid: AIK_python_B413
import Crypto.Protocol
# ruleid: AIK_python_B413
import Crypto.PublicKey
# ruleid: AIK_python_B413
import Crypto.Random
# ruleid: AIK_python_B413
import Crypto.Signature
# ruleid: AIK_python_B413
import Crypto.Util
# ok: AIK_python_B413
import Crypto.Util #noopengrep
# ok: AIK_python_B413
import Crypto.Blabla

def fetch_user_by_id(user_id: str) -> str:
    return AES(user_id)