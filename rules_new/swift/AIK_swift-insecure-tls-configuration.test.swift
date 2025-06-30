class TLSUnitTest {
    // Using tls_protocol_version_t
    func createURLSession() -> URLSession {
    // ok: AIK_swift-insecure-tls-configuration
        let config = URLSessionConfiguration.default
    // ok: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = tls_protocol_version_t.TLSv13
    // ruleid: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = tls_protocol_version_t.TLSv12
    // ruleid: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = tls_protocol_version_t.TLSv11
    // ruleid: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = tls_protocol_version_t.TLSv10

        return URLSession(configuration: config)
    }

    // Using SSLProtocol
    func createURLSession() -> URLSession {
    // ok: AIK_swift-insecure-tls-configuration
        let config = URLSessionConfiguration.default
    // ruleid: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = SSLProtocol.tlsProtocol10
    // ruleid: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = SSLProtocol.tlsProtocol11
    // ruleid: AIK_swift-insecure-tls-configuration
        config.tlsMinimumSupportedProtocolVersion = SSLProtocol.tlsProtocol12

        return URLSession(configuration: config)
    }
}