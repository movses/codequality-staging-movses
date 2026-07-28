(ns unsigned-jwt-test-cases
  (:require [buddy.sign.jws :as jws]
            [buddy.sign.jwt :as jwt]
            [clj-jwt.core :refer :all]
            [clj-jwt.key :refer [public-key]])
  (:import (com.auth0.jwt JWT)
           (com.auth0.jwt.algorithms Algorithm)))

(defn peek-kid-from-jws-header
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (:kid (jws/decode-header token)))

(defn peek-alg-from-jws-header-qualified
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (:alg (buddy.sign.jws/decode-header token)))

(defn peek-header-from-jwt-namespace
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (jwt/decode-header token))

(defn peek-header-from-jwt-namespace-qualified
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (buddy.sign.jwt/decode-header token))

(defn get-claims-no-verify-threaded
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (-> token str->jwt :claims))

(defn get-claims-no-verify-direct
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (:claims (str->jwt token)))

(defn get-user-id-no-verify
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (let [claims (-> token str->jwt :claims)]
    (:user-id claims)))

(defn build-unsigned-token
  [claims]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (-> claims jwt to-str))

(defn verify-and-get-claims-jws
  [token secret]
  ;; ok: AIK_clojure-unsigned-jwt
  (jws/unsign token secret))

(defn verify-and-get-claims-jwt
  [token secret]
  ;; ok: AIK_clojure-unsigned-jwt
  (jwt/unsign token secret))

(defn verify-and-get-claims-clj-jwt
  [token pub-key]
  ;; ok: AIK_clojure-unsigned-jwt
  (let [decoded (str->jwt token)]
    (if (verify decoded pub-key)
      (:claims decoded)
      (throw (ex-info "Invalid signature" {})))))

(defn build-and-sign-token
  [claims secret]
  ;; ok: AIK_clojure-unsigned-jwt
  (-> claims jwt (sign :HS256 secret) to-str))

(defn build-and-sign-token-rsa
  [claims rsa-priv-key]
  ;; ok: AIK_clojure-unsigned-jwt
  (-> claims jwt (sign :RS256 rsa-priv-key) to-str))

(defn get-claim-no-verify-java-jwt
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (-> (JWT/decode token)
      (.getClaim "user-id")
      (.asString)))
 
(defn get-claim-no-verify-java-jwt-qualified
  [token]
  ;; ruleid: AIK_clojure-unsigned-jwt
  (.getSubject (com.auth0.jwt.JWT/decode token)))