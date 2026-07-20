#include <openssl/evp.h>

void encrypt_des(const EVP_CIPHER *cipher, const unsigned char *plaintext, unsigned char *ciphertext, int *len)
{

    unsigned char *key = "01234567890123456789012345678901";
    unsigned char *iv = "0123456789012345";

    EVP_CIPHER_CTX *ctx = EVP_CIPHER_CTX_new();
    EVP_CIPHER_CTX_init(ctx);

    int outlen = 0;

    EVP_EncryptInit_ex(ctx, cipher, NULL, key, iv);
    EVP_EncryptUpdate(ctx, ciphertext, &outlen, plaintext, strlen(plaintext));
    EVP_EncryptFinal_ex(ctx, ciphertext + outlen, &outlen);
    
    *len += outlen;

    EVP_CIPHER_CTX_cleanup(ctx);
    EVP_CIPHER_CTX_free(ctx);
}

int main(int argc, char **argv) {
    // ruleid: AIK_c_crypto_EVP_rc4_40_EVP_rc2_40_cbc
    encrypt_rc4_40(EVP_rc4_40(), "Hello, world!", ciphertext, &len);
    // ruleid: AIK_c_crypto_EVP_rc4_40_EVP_rc2_40_cbc
    encrypt_rc2_40_cbc(EVP_rc2_40_cbc(), "Hello, world!", ciphertext, &len);
    // ruleid: AIK_c_crypto_EVP_rc4_40_EVP_rc2_40_cbc
    encrypt_rc2_64_cbc(EVP_rc2_64_cbc(), "Hello, world!", ciphertext, &len);

    return 0;
}