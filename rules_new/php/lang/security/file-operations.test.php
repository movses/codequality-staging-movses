<?php
define("DEFAULT_PICTURE", "default.png");

$user_id = $_GET['user_id'];
$place_id = $_GET['place_id'];

# ruleid: AIK_php-file-operations
$retrieve_place = file_get_contents("/var/www/html/places/" . $place_id);
echo $retrieve_place;

# ok: AIK_php-file-operations
$retrieve_place = file_get_contents("/var/www/html/places/" . basename($place_id));
# ok: AIK_php-file-operations
$retrieve_place = file_get_contents("/var/www/html/places/" . sha1($_GET['place_id']));
# ok: AIK_php-file-operations
$retrieve_place = file_get_contents("/var/www/html/places/" . md5($_GET['place_id']));

$place_id_int = (int) $_GET['place_id'];
# ok: AIK_php-file-operations
$retrieve_place = file_get_contents("/var/www/html/places/" . $place_id_int);

# ruleid: AIK_php-file-operations
$handle = fopen("/var/www/html/users/profile_pictures/" . $user_id, "r");
while(!feof($handle)) {
    $line = fgets($handle);
    echo $line;
}

# ok: AIK_php-file-operations
$retrieve_default_profile_picture = file_get_contents("/var/www/html/users/profile_pictures/" . DEFAULT_PICTURE);
echo $retrieve_default_profile_picture;

# SSRF will be covered by different rule
# ok: AIK_php-file-operations
$retrieve_default_profile_picture = file_get_contents("https://app.cloudinary.com/images/" . $_GET['profile_uuid']);
echo $retrieve_default_profile_picture;

# SSRF will be covered by different rule
# ok: AIK_php-file-operations
$retrieve_default_profile_picture = file_get_contents("http://app.cloudinary.com/images/" . $_GET['profile_uuid']);
echo $retrieve_default_profile_picture;

# ok: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_FILES['x']['tmp_name']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_FILES['x']['full_path']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_FILES['x']['type']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_FILES['x']['name']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_SERVER['HTTP_X_TEST']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_SERVER['REQUEST_URI']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_SERVER['QUERY_STRING']);

# ok: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_SERVER['DOCUMENT_ROOT']);

# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_SERVER['argv']);

$temp_path = $_FILES[ 'file' ][ 'tmp_name' ];
$upload_path = dirname( __FILE__ ) . DIRECTORY_SEPARATOR . 'user_uploads' . DIRECTORY_SEPARATOR . $_FILES[ 'file' ][ 'name' ];

// ruleid: AIK_php-file-operations
move_uploaded_file( $temp_path, $upload_path );

// This appears to be fine, as PHP suggests that only PHP-uploaded files could be moved: https://www.php.net/manual/en/function.move-uploaded-file.php#Notes.
// This would prevent local files (e.g. /etc/passwd) to be moved / exposed.
// However, it still allows a arbitrary file write (as the path where it's moving to, could be anything - and would be overwritten if it exists)
// ok: AIK_php-file-operations
move_uploaded_file( $upload_path, $temp_path );

$somevar = 'foo';
# ruleid: AIK_php-file-operations
$get_file = file_get_contents("/var/www/html/users/" . $_FILES[$somevar]['name']);
// class A {
//     function a($user_path) {
//         $user = file_get_contents($user_path);
//     }

//     private function b($user_path) {
//         $server_path = 1;
//         $server = file_get_contents($server_path);
//     }

//     function c($user_path, $something_else) {
//         $user = file_get_contents($something_else);
//     }

//     function d($aws_path, $user_path, $server_path) {
//         $user = file_get_contents($aws_path);
//     }
// }