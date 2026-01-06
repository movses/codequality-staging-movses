(ns clojure-weak-ssl-context
  (:import [javax.net.ssl SSLContext]))

;; ruleid: AIK_clojure_insecure_ssl_protocol
(def context (SSLContext/getInstance "SSL"))

;; ruleid: AIK_clojure_insecure_ssl_protocol  
(def insecure-tlsv1-context (javax.net.ssl.SSLContext/getInstance "TLSv1"))

;; ruleid: AIK_clojure_insecure_ssl_protocol
(def insecure-tlsv11-context (SSLContext/getInstance "TLSv1.1"))

;; ok: AIK_clojure_insecure_ssl_protocol
(def safe-tlsv12-context (SSLContext/getInstance "TLSv1.2"))

;; ok: AIK_clojure_insecure_ssl_protocol
(def safe-tlsv13-context (SSLContext/getInstance "TLSv1.3"))

;; ok: AIK_clojure_insecure_ssl_protocol
(def context-with-explicit-tls (SSLContext/getInstance "TLSv1.3"))