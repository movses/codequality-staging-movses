<?php
 
namespace App\Http\Controllers;
 
use App\Models\User;
use Illuminate\View\View;
 
class UserController extends Controller
{
    public function modelsShow(string $id): View
    {
        return view('user.profile', [
            // ruleid: AIK_laravel-sql-injection
            'user' => User::whereRaw('some = ' . $id)
        ]);
    }

    public function dbShow(string $tainted): View
    {
        // ruleid: AIK_laravel-sql-injection
        $users = DB::table('users')->where(1)->select(DB::raw($tainted));
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->selectRaw($tainted);
    }

    public function columnName(Request $request): View
    {
        // ok: AIK_laravel-sql-injection
        $user = User::where([
            ['email', $request->email],
            ['type', '!=', UserTypeEnum::GUEST],
        ])->first();

        $user = User::where([
            // ruleid: AIK_laravel-sql-injection
            [$request->emailColumn, $request->email],
            ['type', '!=', UserTypeEnum::GUEST],
        ])->first();
    }

    public function columnName(Request $request): View
    {
        // ok: AIK_laravel-sql-injection
        $user = User::where([
            ['email', $request->email],
            ['type', '!=', UserTypeEnum::GUEST],
        ])->first();

        // ruleid: AIK_laravel-sql-injection
        $query->where($request->field, 'like', '%' . $search . '%');

        $user = User::where([
            // ruleid: AIK_laravel-sql-injection
            [$request->emailColumn, $request->email],
            ['type', '!=', UserTypeEnum::GUEST],
        ])->first();
    }
}
 
use Closure;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;
 
class EnsureTokenIsValid
{
    public function handle(Request $request, Closure $next): Response
    {
        // ruleid: AIK_laravel-sql-injection
        return DB::table('orders')::whereRaw('some = ' . $request->input('token'));
    }
}
