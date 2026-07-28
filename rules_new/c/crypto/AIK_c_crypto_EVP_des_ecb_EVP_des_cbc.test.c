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
    // ruleid: AIK_c_crypto_EVP_des_ecb_EVP_des_cbc
    encrypt_des(EVP_des_ecb(), "Hello, world!", ciphertext, &len);
    // ruleid: AIK_c_crypto_EVP_des_ecb_EVP_des_cbc
    encrypt_des(EVP_des_cbc(), "Hello, world!", ciphertext, &len);
    // ruleid: AIK_c_crypto_EVP_des_ecb_EVP_des_cbc
    encrypt_des(EVP_des_cfb(), "Hello, world!", ciphertext, &len);
    // ruleid: AIK_c_crypto_EVP_des_ecb_EVP_des_cbc
    encrypt_des(EVP_des_ofb(), "Hello, world!", ciphertext, &len);
    // ruleid: AIK_c_crypto_EVP_des_ecb_EVP_des_cbc
    encrypt_des(EVP_desx_cbc(), "Hello, world!", ciphertext, &len);

    return 0;
}