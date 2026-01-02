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
  (-> word
      (str/replace ".test" "")
      (str/replace ",test" "")
;; ok: read-string-unsafe
      read-string))

(ns clojure-read-string
  (:require [clojure.edn :as edn]))

(defn vulnerable [x]
;; ruleid: read-string-unsafe
  (read-string x))

(defn read-string-eval-false-not-vulnerable [x]
;; ok: read-string-unsafe
  (binding [*read-eval* false] (read-string x)))

(defn read-eval-false-not-vulnerable [x]
;; ok: read-string-unsafe
  (binding [*read-eval* false] (read x)))

(defn vulnerable-read [x]
;; ruleid: read-string-unsafe
  (read x))

(defn not-vulnerable [x]
;; ok: read-string-unsafe
  (edn/read-string x))

(ns clojure-read-string-not-vulnerable
(:refer-clojure :exclude [read read-string]))

(defn read-string [^"[B" v]
  (String. v))

(defn not-vulnerable [x]
;; ok: read-string-unsafe
  (read-string x))