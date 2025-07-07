#![forbid(unsafe_code, clippy::unwrap_used)]
#![allow(clippy::needless_return)]
#![warn(clippy::await_holding_lock, clippy::inefficient_to_string)]

use eventsource_stream::Eventsource;
pub use futures::Stream;
use futures::StreamExt;
use parking_lot::RwLock;
use reqwest::header::{self, HeaderMap, HeaderValue};
use reqwest::{Method, StatusCode};
use std::borrow::Cow;
use std::sync::Arc;
use thiserror::Error;
use tracing::*;
use jsonwebtoken::{Validation, Algorithm};

use serde::de::DeserializeOwned;
use serde::{Deserialize, Serialize};

fn decode_auth_token<T: DeserializeOwned>(token: &str) -> Result<T, Error> {
    let decoding_key = jsonwebtoken::DecodingKey::from_secret(&[]);

    let mut validation = jsonwebtoken::Validation::new(jsonwebtoken::Algorithm::EdDSA);
    // ruleid: AIK_Rust-jwt-insecure-signature-validation
    validation.insecure_disable_signature_validation();

    return jsonwebtoken::decode::<T>(token, &decoding_key, &validation)
        .map(|data| data.claims)
        .map_err(Error::InvalidToken);
}


fn decode_auth_token_safe<T: DeserializeOwned>(token: &str) -> Result<T, Error> {
    let decoding_key = jsonwebtoken::DecodingKey::from_secret(&[]);

    let mut validation = Validation::new(Algorithm::HS256);
    validation.leeway = 5;
    // Setting audience
    validation.set_audience(&["Me"]); 
    validation.set_audience(&["Me", "You"]); 
    // or issuer
    validation.set_issuer(&["Me"]);
    validation.set_issuer(&["Me", "You"]); 
    // ok: AIK_Rust-jwt-insecure-signature-validation
    validation.set_required_spec_claims(&["exp", "iss", "aud"]);

    return jsonwebtoken::decode::<T>(token, &decoding_key, &validation)
        .map(|data| data.claims)
        .map_err(Error::InvalidToken);
}
