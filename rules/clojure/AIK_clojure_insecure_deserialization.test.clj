(ns com.opengrep.test
  (:require [clojure.java.shell :refer [sh]]
            [clojure.tools.logging :as log]
            [clojure.string :refer [trim]]
            [clojure.java.io :as io])
  (:use [clojure.string :only [replace-first split upper-case trim-newline join]]
         [clojure.java.shell :only [sh]]
         [clojure.tools.cli :only (cli)]))

(ns playground
  (:require [clojure.string :as str]))

(defn- treat-dot-commas [word]
;; ruleid: AIK_clojure_insecure_deserialization_read
  (-> word
      (str/replace ".test" "")
      (str/replace ",test" "")
      read-string))

(ns clojure-read-string
  (:require [clojure.edn :as edn]))

(defn vulnerable [x]
;; ruleid: AIK_clojure_insecure_deserialization_read
  (read-string x))

(defn read-string-eval-false-not-vulnerable [x]
;; ok: AIK_clojure_insecure_deserialization_read
  (binding [*read-eval* false] (read-string x)))

(defn read-eval-false-not-vulnerable [x]
;; ok: AIK_clojure_insecure_deserialization_read
  (binding [*read-eval* false] (read x)))

(defn vulnerable-read [x]
;; ruleid: AIK_clojure_insecure_deserialization_read
  (read x))

(defn not-vulnerable [x]
;; ok: AIK_clojure_insecure_deserialization_read
  (edn/read-string x))

(ns clojure-read-string-not-vulnerable
(:refer-clojure :exclude [read read-string]))

(defn read-string [^"[B" v]
  (String. v))

(defn not-vulnerable [x]
;; ok: AIK_clojure_insecure_deserialization_read
  (read-string x))