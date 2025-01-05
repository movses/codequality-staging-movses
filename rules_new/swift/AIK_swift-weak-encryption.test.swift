class WeakEncryptionTests {
    func encrypt(key: Key, padding: Padding) {
        // ...

        // BAD: ECB is used for block mode
        let blockMode = ECB()
        // ruleid: AIK_swift-weak-encryption
        _ = try AES(key: key, blockMode: blockMode, padding: padding)
        // ruleid: AIK_swift-weak-encryption
        _ = try AES(key: key, blockMode: blockMode)
        // ruleid: AIK_swift-weak-encryption
        _ = try Blowfish(key: key, blockMode: blockMode, padding: padding)

        let aesBlockMode = CBC(iv: AES.randomIV(AES.blockSize))
        let blowfishBlockMode = CBC(iv: Blowfish.randomIV(Blowfish.blockSize))
        // ok: AIK_swift-weak-encryption
        _ = try AES(key: key, blockMode: aesBlockMode, padding: padding)
        // ok: AIK_swift-weak-encryption
        _ = try AES(key: key, blockMode: aesBlockMode)
        // ruleid: AIK_swift-weak-encryption
        _ = try Blowfish(key: key, blockMode: blowfishBlockMode, padding: padding)

        // ...
    }

    let plainText = "Hello, World!"

    // ruleid: AIK_swift-weak-encryption
    let encryptPlainText = try Blowfish(key: plainText, blockMode: blockMode, padding: padding)

    public func generateKey(fromData data: Data, dedupKey inDedupKey: Data?) -> Data? {
        var dedup = inDedupKey
        if dedup == nil {
            dedup = Data.random(length: CryptographyImpl.EncryptKeyLengthInBytes)
        }

        guard let dedup = dedup,
            dedup.count != 0,
            data.count != 0
        else {
            print("generateKey - data or dedup key are empty")
            return nil
        }

    // ok: AIK_swift-weak-encryption
        let hashedData = SHA256.hash(data: data)
        let dedupKeyTmp = data + hashedData
    // ok: AIK_swift-weak-encryption
        let key = SHA256.hash(data: dedupKeyTmp)
        return key.data
    }

    // ruleid: AIK_swift-weak-encryption
    private let aes = try! AES(key: "MySecretKey", iv: "@^ifywbrfvgijokwnvfoiw")  // aes256

    // ok: AIK_swift-weak-encryption
    private let aes_safe = try! AES(key: my_key, iv: some_var)  // aes256

    public func methodToCallEncryption(stringToEncrypt: String) -> String {
        let iVValue: String = "nzug8FrX"
        let keyValue = IAppConfig.key  
        let encoded = stringToEncrypt.desEncrypt(key: keyValue, iv: iVValue)
        return encoded!
    }

    func desEncrypt(key: String, iv: String, options: Int = kCCOptionPKCS7Padding) -> String? {
        if let keyData = key.data(using: String.Encoding.utf8),
            let data = self.data(using: String.Encoding.utf8),
            let cryptData = NSMutableData(length: Int((data.count)) + kCCBlockSizeDES)
        {

            let keyLength = size_t(kCCKeySizeDES)
    // ruleid: AIK_swift-weak-encryption
            let operation: CCOperation = UInt32(kCCEncrypt)
            let algoritm: CCAlgorithm = UInt32(kCCAlgorithmDES)
            let options: CCOptions = UInt32(options)

            var numBytesEncrypted: size_t = 0

            let cryptStatus = CCCrypt(
                operation,
                algoritm,
                options,
                (keyData as NSData).bytes, keyLength,
                iv,
                (data as NSData).bytes, data.count,
                cryptData.mutableBytes, cryptData.length,
                &numBytesEncrypted)

            if UInt32(cryptStatus) == UInt32(kCCSuccess) {
                cryptData.length = Int(numBytesEncrypted)
                let base64cryptString = cryptData.base64EncodedString(
                    options: .lineLength64Characters)
                return base64cryptString

            } else {
                return nil
            }
        }
        return nil
    }

    func sha1Hash(_ string: String) -> String {
        let data = string.data(using: .utf8)!
        var digest = [UInt8](repeating: 0, count: Int(CC_SHA1_DIGEST_LENGTH))
    // ruleid: AIK_swift-weak-encryption
        data.withUnsafeBytes {
            _ = CC_SHA1($0.baseAddress, CC_LONG(data.count), &digest)
        }
        let hexBytes = digest.map { String(format: "%02hhx", $0) }
        return hexBytes.joined()
    }

    func sha512Hash(_ string: String) -> String {
        let data = string.data(using: .utf8)!
        var digest = [UInt8](repeating: 0, count: Int(CC_SHA512_DIGEST_LENGTH))
    // ok: AIK_swift-weak-encryption
        data.withUnsafeBytes {
            _ = CC_SHA512($0.baseAddress, CC_LONG(data.count), &digest)
        }
        let hexBytes = digest.map { String(format: "%02hhx", $0) }
        return hexBytes.joined()
    }

    

    func encryptAES(text: String) -> String {
        let data = text.data(using: .utf8)!
        let cryptData = NSMutableData(length: Int(CC_AES_BLOCK_SIZE) + data.count)!
        let cryptPointer = cryptData.mutableBytes.assumingMemoryBound(to: UInt8.self)
        let dataLength = size_t(data.count)
        let keyPointer = keyData.bytes.assumingMemoryBound(to: UInt8.self)
        let ivPointer = ivData.bytes.assumingMemoryBound(to: UInt8.self)
        let cryptLength = size_t(cryptData.length)
        var bytesLength = Int(0)

    // ruleid: AIK_swift-weak-encryption
        let status = CCCrypt(
            CCOperation(kCCEncrypt), CCAlgorithm(kCCAlgorithmAES), CCOptions(kCCOptionPKCS7Padding),
            keyPointer, keyLength, ivPointer, data.bytes, dataLength, cryptPointer, cryptLength,
            &bytesLength)

        if UInt32(status) == UInt32(kCCSuccess) {
            cryptData.length = bytesLength
            let base64cryptString = cryptData.base64EncodedString(options: .lineLength64Characters)
            return base64cryptString
        } else {
            return ""
        }
    }

    func HmacSha512(text: String) -> String {
        let data = text.data(using: .utf8)!
        let cryptData = NSMutableData(length: Int(CC_SHA_512_BLOCK_SIZE) + data.count)!
        let cryptPointer = cryptData.mutableBytes.assumingMemoryBound(to: UInt8.self)
        let dataLength = size_t(data.count)
        let keyPointer = keyData.bytes.assumingMemoryBound(to: UInt8.self)
        let ivPointer = ivData.bytes.assumingMemoryBound(to: UInt8.self)
        let cryptLength = size_t(cryptData.length)
        var bytesLength = Int(0)

    // ok: AIK_swift-weak-encryption
        let status = CCCrypt(
            CCOperation(kCCEncrypt), CCAlgorithm(kCCHmacAlgSHA512), CCOptions(kCCOptionPKCS7Padding),
            keyPointer, keyLength, ivPointer, data.bytes, dataLength, cryptPointer, cryptLength,
            &bytesLength)

        if UInt32(status) == UInt32(kCCSuccess) {
            cryptData.length = bytesLength
            let base64cryptString = cryptData.base64EncodedString(options: .lineLength64Characters)
            return base64cryptString
        } else {
            return ""
        }
    }

}
