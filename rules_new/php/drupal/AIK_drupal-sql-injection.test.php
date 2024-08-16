<?php
 
namespace App\Http\Controllers;
 
use Drupal\Core\Database\Database;
 
function test(string $tainted)
{
    // ruleid: AIK_drupal-sql-injection
    Database::getConnection()->query('SELECT foo FROM {table} t WHERE t.name = '. $_GET['user']);
    // ruleid: AIK_drupal-sql-injection
    Database::getConnection()->query('SELECT foo FROM {table} t WHERE t.name = '. $_SERVER['HTTP_ACCEPT']);
    // ruleid: AIK_drupal-sql-injection
    Database::getConnection()->query('SELECT foo FROM {table} t WHERE t.name = '. $tainted);
    // ruleid: AIK_drupal-sql-injection
    Database::getConnection()->query("SELECT foo FROM {table} t WHERE t.name = " + $tainted);
    // ok: AIK_drupal-sql-injection
    Database::getConnection()->query('SELECT foo FROM {table} t WHERE t.name = '. (int)$tainted);

     $conn = Database::getConnection();
     // ruleid: AIK_drupal-sql-injection
     $conn->query('SELECT foo FROM {table} t WHERE t.name = '. $_GET['user']);

}

function handle(Request $request, Closure $next): Response
{
    // ruleid: AIK_drupal-sql-injection
    return Database::getConnection()->query('SELECT foo FROM {table} t WHERE t.name = ' . $request->input('token'));
}