import ssl

# ruleid: AIK_python_B502
_openssl_versions[ssl.PROTOCOL_SSLv3] = "test"
# ruleid: AIK_python_B502
_openssl_versions[ssl.PROTOCOL_SSLv2] = "test"
# ruleid: AIK_python_B502
_openssl_versions[ssl.SSLv2_METHOD] = "test"
# ruleid: AIK_python_B502
_openssl_versions[ssl.SSLv23_METHOD] = "test"
# ruleid: AIK_python_B502
_openssl_versions[ssl.PROTOCOL_TLSv1] = "test"
# ruleid: AIK_python_B502
_openssl_versions[ssl.SSLv3_METHOD] = "test"
# ruleid: AIK_python_B502
_openssl_versions[ssl.TLSv1_METHOD] = "test"
# ok: AIK_python_B502
_openssl_versions[ssl.PROTOCOL_SSLv3] = "test" #nosec
