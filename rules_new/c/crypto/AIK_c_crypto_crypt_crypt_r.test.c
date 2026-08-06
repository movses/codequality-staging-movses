#include <crypt.h>

int main(int argc, char **argv)
{
    char *password = "password";
    char *salt = "salt";
    // ruleid: AIK_c_crypto_crypt_crypt_r
    char *encrypted = crypt(password, salt);
    // ruleid: AIK_c_crypto_crypt_crypt_r
    char *encrypted_r = crypt_r(password, salt, &result);
    printf("Encrypted password: %s\n", encrypted);
    return 0;
}