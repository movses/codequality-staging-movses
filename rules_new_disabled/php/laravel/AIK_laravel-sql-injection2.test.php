<?php
 
namespace App\Http\Controllers;
 
use App\Models\User;
use Illuminate\View\View;
 
class UserController extends Controller
{
    

    public function show(string $contact): Responsable
    {
        // ruleid: AIK_laravel-sql-injection2
        $c = DB::select("select * from contacts where id = $contact");
        return Smokescreen::transform($c);
    }
    

    public function show(string $contact): Responsable
    {
        // ruleid: AIK_laravel-sql-injection2
        $c = DB::scalar("$contact");
        return Smokescreen::transform($c);
    }
    

    public function show(string $contact): Responsable
    {
        // ruleid: AIK_laravel-sql-injection2
        $c = DB::selectResultSets($contact);
        return Smokescreen::transform($c);
    }
    

    public function show(string $contact): Responsable
    {
        // ok: AIK_laravel-sql-injection2
        $c = DB::update("select * from contacts where id = contact");
        return Smokescreen::transform($c);
    }

    public function show(string $contact): Responsable
    {
        $c = DB::table("table")->$select([
            ['notification_channel_id', 3],
            ['identifier', $contact],
            ['user_id', $id],
        ])->first();
    }
}
