<?php

$foo = $_GET['foo'];
$bar = new DOMXPath($baz);

// ruleid: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . $foo . "']");

// ruleid: AIK_php_xpath_injection
$bar->evaluate("//qux[@foo='" . $_POST['foo'] . "']");

// ruleid: AIK_php_xpath_injection
(new DOMXPath($baz))->query($_REQUEST['foo']);

// ruleid: AIK_php_xpath_injection
(new DOMXPath($baz))->evaluate($_GET['foo']);

$qux = simplexml_load_string($baz);
// ruleid: AIK_php_xpath_injection
$qux->xpath("//qux[foo='" . $_COOKIE['foo'] . "']");

$quux = "//qux[@foo='" . $foo . "']";
// ruleid: AIK_php_xpath_injection
$bar->query($quux);

class Foo {
    public function bar($foo) {
        $bar = new DOMXPath($baz);
        // ruleid: AIK_php_xpath_injection
        $bar->query($foo);
    }

    public function baz($foo) {
        // ruleid: AIK_php_xpath_injection
        $baz->xpath($foo);
    }

    public function qux(int $foo) {
        $bar = new DOMXPath($baz);
        // ok: AIK_php_xpath_injection
        $bar->query($foo);
    }
}

// ok: AIK_php_xpath_injection
$bar->query("//qux");

// ok: AIK_php_xpath_injection
$bar->evaluate("//qux[@foo='" . (int) $_GET['foo'] . "']");

// ok: AIK_php_xpath_injection
$foo->query($_GET['bar']);

// ok: AIK_php_xpath_injection
$qux->xpath("//qux");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . intval($_GET['foo']) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . floatval($_GET['foo']) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . boolval($_GET['foo']) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . filter_var($_GET['foo'], FILTER_VALIDATE_INT) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . filter_var($_GET['foo'], FILTER_VALIDATE_FLOAT) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . filter_var($_GET['foo'], FILTER_VALIDATE_BOOLEAN) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . filter_var($_GET['foo'], FILTER_SANITIZE_NUMBER_INT) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . filter_var($_GET['foo'], FILTER_SANITIZE_NUMBER_FLOAT, FILTER_FLAG_ALLOW_FRACTION) . "']");

// ruleid: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . filter_var($_GET['foo'], FILTER_DEFAULT) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . preg_replace('#' . XPath::DOUBLE_QUOTE . '#', '', $_GET['foo']) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . str_replace(Mo_SAML_XPath::DOUBLE_QUOTE, '', $_GET['foo']) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . XPath::filterAttrValue($_GET['foo'], XPath::DOUBLE_QUOTE) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . Mo_SAML_XPath::filterAttrValue($_GET['foo'], Mo_SAML_XPath::DOUBLE_QUOTE) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo='" . mo_saml_filter_attr_value($_GET['foo'], Mo_SAML_XPath::DOUBLE_QUOTE) . "']");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo=" . DOMXPath::quote($_GET['foo']) . "]");

// ok: AIK_php_xpath_injection
$bar->query("//qux[@foo=" . \DOMXPath::quote($_GET['foo']) . "]");
