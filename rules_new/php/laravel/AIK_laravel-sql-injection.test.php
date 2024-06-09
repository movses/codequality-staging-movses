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

        // ruleid: AIK_laravel-sql-injection
        $query->where($request->field, 'like', '%' . $search . '%');

        Integrations::where([
            // ruleid: AIK_laravel-sql-injection
            $request->id => $request->id,
            'user_id' => Auth::id(),
            'team_id' => Auth::user()->currentTeam->id
        ])->delete();

        $user = User::where([
            // ruleid: AIK_laravel-sql-injection
            [$request->emailColumn, $request->email],
            ['type', '!=', UserTypeEnum::GUEST],
        ])->first();
    }

    public function falsesRegression($tainted): View
    {
        $translation = Translation::where([
              ['translation_key', '=', 'helpcenter.entry.content.' . $tainted],
              ['language_id', '=', $tainted->id],
              ['type', '=', 'helpcenter'],
        ])->first();

        $attachments = Upload::orderBy('created_at','DESC')->where([
            ['path', '=', $tainted]])->first();

        $deviceinput = DeviceInput::where([
            ['device_id', $tainted],
            ['topic', $tainted],
        ])->first();

        $instance = NotificationInstance::where([
            ['notification_channel_id', 3],
            ['identifier', $identifier],
            ['user_id', $id],
        ])->first();

        $q->join('users', 'recordtype_user.user_id', 'users.id')
            ->where('location', '=', $tainted->locationName)
            ->orWhereNull('location');
    }

    public function truesRegression($tainted): View
    {
        // ruleid: AIK_laravel-sql-injection
        $entities = $class::where($tainted->statusName, $tainted->statusCode)->get();

        // ruleid: AIK_laravel-sql-injection
        $tags = $tags->orderByRaw($tainted . ' ' . $tainted)->paginate($tainted);

        // ruleid: AIK_laravel-sql-injection
        $suggestions = sCode::whereIn('code', $tainted)->orderByRaw($tainted)->get();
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




use Illuminate\Support\Facades\DB;


class UserController extends Controller
{ 

  public function show(stirng $contact):Repon
  {
      // ruleid: AIK_laravel-sql-injection-v3
      $users = DB::select("select * from users where id = $contact");
      return view('user.index', ['users' => $users]);
  }


}