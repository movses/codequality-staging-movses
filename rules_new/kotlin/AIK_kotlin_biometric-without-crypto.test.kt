val biometricPrompt: BiometricPrompt = BiometricPrompt(activity, executor, callback)
// ruleid: AIK_kotlin_biometric-without-crypto
biometricPrompt.authenticate(promptInfo)

val biometricPrompt2: BiometricPrompt = BiometricPrompt(activity, executor, callback)
// ok: AIK_kotlin_biometric-without-crypto
biometricPrompt2.authenticate(promptInfo, BiometricPrompt.CryptoObject(cipher))