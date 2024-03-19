<?php
// next 5 lines are important to show fail case in earlier semgrep versions
if (strpos($_SERVER['QUERY_STRING'] ?? '','failsafe') !== FALSE) {
  opcache_reset();
}
$is_admin = ($_SERVER['SRVMGMT_ENABLE_ADMIN'] ?? "no") === "yes";
$prefix = $_SERVER['SRVMGMT_PREFIX'] ?? '';

$functions = [
    'action' => [
        'func' => function($code) {
            // ruleid: AIK_eval-use
            eval($code);
        }
    ]
];
