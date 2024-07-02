<?php
  
use Illuminate\Support\Facades\DB;


class UserController extends Controller
{ 

  public function show(stirng $contact):Repon
  {
      // ruleid: AIK_laravel-sql-injection
      $users = DB::select("select * from users where id = $contact");
      return view('user.index', ['users' => $users]);
  }


}