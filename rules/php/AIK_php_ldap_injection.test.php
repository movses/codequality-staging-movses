<?php

$foo = $_GET['foo'];
// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . $foo . ")");

// ruleid: AIK_php_ldap_injection
ldap_list($bar, $baz, "(cn=" . $_POST['foo'] . ")");

// ruleid: AIK_php_ldap_injection
ldap_read($bar, $baz, $_REQUEST['foo']);

// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, $_COOKIE['foo']);

$qux = "(uid=" . $foo . ")";
// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, $qux, array("cn"));

class Foo {
    public function bar($foo) {
        // ruleid: AIK_php_ldap_injection
        ldap_search($bar, $baz, "(uid=" . $foo . ")");
    }

    private function baz(string $foo) {
        // ruleid: AIK_php_ldap_injection
        ldap_list($bar, $baz, $foo);
    }

    public function qux(int $foo) {
        // ok: AIK_php_ldap_injection
        ldap_read($bar, $baz, "(uid=" . $foo . ")");
    }
}

function quux($foo) {
    // ruleid: AIK_php_ldap_injection
    ldap_search($bar, $baz, "(uid=" . $foo . ")");
}

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=foo)");

// ok: AIK_php_ldap_injection
ldap_search($bar, $_GET['foo'], "(uid=bar)");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . ldap_escape($_GET['foo'], "", LDAP_ESCAPE_FILTER) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . ldap_escape($_GET['foo']) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . ldap_escape($_GET['foo'], "", LDAP_ESCAPE_FILTER | LDAP_ESCAPE_DN) . ")");

// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . ldap_escape($_GET['foo'], "", LDAP_ESCAPE_DN) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . Ldap::escape($_GET['foo']) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . Ldap::escape($_GET['foo'], "", Ldap::ESCAPE_FILTER) . ")");

// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . Ldap::escape($_GET['foo'], "", Ldap::ESCAPE_DN) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . \Symfony\Component\Ldap\Ldap::escape($_GET['foo']) . ")");

// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . \Symfony\Component\Ldap\Ldap::escape($_GET['foo'], "", \Symfony\Component\Ldap\Ldap::ESCAPE_DN) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . \Laminas\Ldap\Filter::escapeValue($_GET['foo']) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . \Zend\Ldap\Filter::escapeValue($_GET['foo']) . ")");

// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . htmlspecialchars($_GET['foo']) . ")");

// ruleid: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . addslashes($_GET['foo']) . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=" . (int) $_GET['foo'] . ")");

// ok: AIK_php_ldap_injection
ldap_search($bar, $baz, "(uid=bar)", array($_GET['foo']));
