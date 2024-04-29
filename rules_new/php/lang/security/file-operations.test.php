<?php
define("DEFAULT_PICTURE", "default.png");

$user_id = $_GET['user_id'];
$place_id = $_GET['place_id'];

# ruleid: AIK_php-file-operations
$retrieve_place = file_get_contents("/var/www/html/places/" . $place_id);
echo $retrieve_place;

# ruleid: AIK_php-file-operations
$handle = fopen("/var/www/html/users/profile_pictures/" . $user_id, "r");
while(!feof($handle)) {
    $line = fgets($handle);
    echo $line;
}

# ok: AIK_php-file-operations
$retrieve_default_profile_picture = file_get_contents("/var/www/html/users/profile_pictures/" . DEFAULT_PICTURE);
echo $retrieve_default_profile_picture;

# ruleid: AIK_php-file-operations
$does_file_exist = file_exists("/var/www/html/users/" . $_GET['user_id']);

// class A {
//     function a($user_path) {
//         # ruleid: AIK_php-file-operations
//         $user = file_get_contents($user_path);
//     }

//     private function b($user_path) {
//         $server_path = 1;
//         # ok: AIK_php-file-operations
//         $server = file_get_contents($server_path);
//     }

//     function c($user_path, $something_else) {
//         # ruleid: AIK_php-file-operations
//         $user = file_get_contents($something_else);
//     }

//     function d($aws_path, $user_path, $server_path) {
//         # ruleid: AIK_php-file-operations
//         $user = file_get_contents($aws_path);
//     }
// }