use reqwest::header;

// ruleid: AIK_Rust-insecure-tls-handle
let client = reqwest::Client::builder()
    .danger_accept_invalid_hostnames(true)
    .build();

// ruleid: AIK_Rust-insecure-tls-handle
let client = reqwest::Client::builder()
    .danger_accept_invalid_certs(true)
    .build();

// ruleid: AIK_Rust-insecure-tls-handle
let client = reqwest::Client::builder()
    .user_agent("USER AGENT")
    .cookie_store(true)
    .danger_accept_invalid_hostnames(true)
    .build();

// ok: AIK_Rust-insecure-tls-handle
let client = reqwest::Client::builder()
    .user_agent("USER AGENT")
    .cookie_store(true)
    .danger_accept_invalid_certs(allow_self_signed)
    .build();

// ok: AIK_Rust-insecure-tls-handle
let client = reqwest::Client::builder()
    .user_agent("USER AGENT")
    .build();

pub fn test(base_url: &str, allow_self_signed: bool) -> Result<Self, NextCloudError> {
    let base_url = Url::parse(base_url)?;
    // ok: AIK_Rust-insecure-tls-handle
    let http = reqwest::Client::builder()
        .danger_accept_invalid_certs(allow_self_signed)
        .build()?;
    Ok(Client { http, base_url })
}

pub fn test2(base_url: &str, allow_self_signed: bool) -> Result<Self, NextCloudError> {
    let base_url = Url::parse(base_url)?;
    // ruleid: AIK_Rust-insecure-tls-handle
    let http = reqwest::Client::builder()
        .danger_accept_invalid_certs(true)
        .build()?;
    Ok(Client { http, base_url })
}

pub fn tls_connector() -> Result<TlsConnector, Error> {
    let cert_path = "../".to_owned()
        + &std::env::var("CA_CERT_PATH").unwrap_or_else(|_| "ci/cert/ca.crt".to_owned());
    let mut cert_file = File::open(cert_path)?;
    let mut buf = vec![];
    cert_file.read_to_end(&mut buf)?;
    let cert: Certificate = Certificate::from_pem(&buf[..]).unwrap();
    // ruleid: AIK_Rust-insecure-tls-handle
    Ok(TlsConnector::builder()
        .danger_accept_invalid_hostnames(true)
        .add_root_certificate(cert)
        .build()
        .unwrap())
}

pub fn safe_tls_connector() -> Result<TlsConnector, Error> {
    let cert_path = "../".to_owned()
        + &std::env::var("CA_CERT_PATH").unwrap_or_else(|_| "ci/cert/ca.crt".to_owned());
    let mut cert_file = File::open(cert_path)?;
    let mut buf = vec![];
    cert_file.read_to_end(&mut buf)?;
    let cert: Certificate = Certificate::from_pem(&buf[..]).unwrap();
    // ok: AIK_Rust-insecure-tls-handle
    Ok(TlsConnector::builder()
        .danger_accept_invalid_hostnames(allow_self_signed)
        .add_root_certificate(cert)
        .build()
        .unwrap())
}

pub async fn notify_tx(tx_id: &[u8], notify_tx_url: &str) -> anyhow::Result<()> {
    let mut tx_id = tx_id.to_vec();
    tx_id.reverse();
    let url = notify_tx_url.to_string() + &hex::encode(&tx_id);
    // ruleid: AIK_Rust-insecure-tls-handle
    let res = reqwest::Client::builder().danger_accept_invalid_certs(true)
        .build()?.get(url).send().await;
    if let Err(e) = res {
        log::warn!("Failed to notify new tx: {}", e.to_string());
    }

    Ok(())
}

pub async fn notify_tx(tx_id: &[u8], notify_tx_url: &str) -> anyhow::Result<()> {
    let mut tx_id = tx_id.to_vec();
    tx_id.reverse();
    let url = notify_tx_url.to_string() + &hex::encode(&tx_id);
    // ruleid: AIK_Rust-insecure-tls-handle
    let res = reqwest::Client::builder().danger_accept_invalid_hostnames(true)
        .build()?.get(url).send().await;
    if let Err(e) = res {
        log::warn!("Failed to notify new tx: {}", e.to_string());
    }

    Ok(())
}
