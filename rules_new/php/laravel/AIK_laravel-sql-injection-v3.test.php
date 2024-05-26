<?php

// Controller

namespace App\Http\Controllers;
 
use App\Http\Controllers\Controller;
use App\Models\Post;
use App\Models\User;
use Illuminate\Support\Facades\DB;
 
class UserController extends Controller
{
  public function test0($id)
  {
    $users = DB::connection('sqlite')
    // ruleid: AIK_laravel-sql-injection-v3
      ->select('select * from users where id = '.$id.' and smth = ?', [1]);
    return view('user.index', ['users' => $users]);
  }

  public function test1($id)
  {
    $conn = DB::connection('sqlite');
  // ruleid: AIK_laravel-sql-injection-v3
    $users = $conn->select('select * from users where id = '.$id.' and smth = ?', [1]);
    return view('user.index', ['users' => $users]);
  }

  public function test1($id)
  {
    $pdo = DB::connection()->getPdo();
  // ruleid: AIK_laravel-sql-injection-v3
    $users = $pdo->query('select * from users where id = '.$id);
    return view('user.index', ['users' => $users]);
  }

  public function test2($email)
  {
    // ruleid: AIK_laravel-sql-injection-v3
    $users = DB::table('users')->whereRaw('email = "'.$email.'"')->get();
    return view('user.index', ['users' => $users]);
  }

  public function test3($email)
  {
    // ruleid: AIK_laravel-sql-injection-v3
    $posts = Post::whereRaw("email = $email")->get();
    return view('user.index', ['users' => $posts]);
  }

  public function test2($id)
  {
    // ok: AIK_laravel-sql-injection-v3
    $users = DB::select('select * from users where id = ?', [$id]);
    return view('user.index', ['users' => $users]);
  }

  public function show($contact)
  {
      // ruleid: AIK_laravel-sql-injection-v3
      $users = DB::select("select * from users where id = $contact");
      return view('user.index', ['users' => $users]);
  }
  

  public function show(string $contact): Responsable
  {
      // ruleid: AIK_laravel-sql-injection-v3
      $c = DB::scalar("$contact");
      return Smokescreen::transform($c);
  }
  

  public function show(string $contact): Responsable
  {
      // ruleid: AIK_laravel-sql-injection-v3
      $c = DB::select($contact);
      return Smokescreen::transform($c);
  }  

  public function show(string $contact): Responsable
  {
      // ok: AIK_laravel-sql-injection-v3
      $c = DB::update("select * from contacts where id = contact");
      return Smokescreen::transform($c);
  }

  public function show(string $contact): Responsable
  {
      // ok: AIK_laravel-sql-injection-v3
      $c = DB::table("table")->$select([
        ['notification_channel_id', 3],
        ['identifier', $contact],
        ['user_id', $id],
      ])->first();
  }

  public function modelsShow(string $id): View
  {
      return view('user.profile', [
          // ruleid: AIK_laravel-sql-injection-v3
          'user' => User::whereRaw('some = ' . $id)
      ]);
  }
  
  public function dbShow(string $tainted): View
  {
      // ruleid: AIK_laravel-sql-injection-v3
      $users = DB::table('users')->where(1)->select(DB::raw($tainted));
      // ruleid: AIK_laravel-sql-injection-v3
      $orders = DB::table('orders')->selectRaw($tainted);
  }

  public function columnName(Request $request): View
    {
        // ok: AIK_laravel-sql-injection-v3
        $user = User::where([
            ['email', $request->email],
            ['type', '!=', UserTypeEnum::GUEST],
        ])->first();

        // ruleid: AIK_laravel-sql-injection-v3
        Post::where($request->field, 'like', '%' . $search . '%');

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
        // ruleid: AIK_laravel-sql-injection-v3
        $entities = DB::where($tainted->statusName, $tainted->statusCode)->get();

        // ruleid: AIK_laravel-sql-injection-v3
        $tags = DB::orderByRaw($tainted . ' ' . $tainted)->paginate($tainted);

        // ruleid: AIK_laravel-sql-injection-v3
        $suggestions = DB::whereIn('code', $tainted)->orderByRaw($tainted)->get();
    }

}

class ProvisionServer extends Controller
{
  public function __invoke($name)
  {
    // ruleid: AIK_laravel-sql-injection-v3
    DB::unprepared('update users set votes = 100 where name = "'.$name.'"');
    return view('user.index', []);
  }
}

// Router

use Illuminate\Support\Facades\Route;

Route::get('/posts/{post}', function ($id) {
  // ruleid: AIK_laravel-sql-injection-v3
  DB::update("update users set votes = $id");
  return view('user.index', []);
});

Route::get('/posts-ok/{post}', function ($name) {
  $id = "hardcoded-id";
  // ok: AIK_laravel-sql-injection-v3
  DB::update('update users set votes = '.$id);
  return view('user.index', []);
});

// Middleware

use Illuminate\Http\Request;

class AfterMiddleware
{
  public function handle($request, Closure $next)
  {
    $response = $next($request);
    $id = $request->input('id');
    // ruleid: AIK_laravel-sql-injection-v3
    $users = DB::raw('SELECT COUNT(*) as user_count FROM users WHERE id = '.$id);
    log($users);
    return $response;
  }

  protected static function getApiUserInfo(Request $request) {
    $id = $request->input('id');
    $response_type = $request->input('response_type');
    // ruleid: AIK_laravel-sql-injection-v3
    $orders = DB::table('orders')->selectRaw('price * where id = '.$id);
    return do_smth($orders);
  }

  protected static function okGetApiUserInfo0(Request $request) {
    $data = $request->validate([
        'name' => 'required',
        'smth' => 'required',
    ]);
    // ok: AIK_laravel-sql-injection-v3
    User::insert($data);
    return "ok";
  }

  protected static function okGetApiUserInfo0(Request $request) {
    // ok: AIK_laravel-sql-injection-v3
    User::insert(['name' => $request->input('id')]);
    return "ok";
  }

  public function columnName(Request $request): View
  {
      // ok: AIK_laravel-sql-injection-v3
      $user = User::where([
          ['email', $request->email],
          ['type', '!=', UserTypeEnum::GUEST],
      ])->first();

      // ruleid: AIK_laravel-sql-injection-v3
      User::where($request->field, 'like', '%' . $search . '%'); 

      // ok: AIK_laravel-sql-injection-v3
      User::where('column', 'like', '%' . $request->field . '%');      
  }
}

// FormRequest
use Illuminate\Foundation\Http\FormRequest;

class TestRequest extends FormRequest
{
    public function rules()
    {
        $id = $this->input('id');
        // ruleid: AIK_laravel-sql-injection-v3
        $orders = DB::table('orders')->selectRaw('price * where id = '.$id);
        $rule = do_smth($orders);

        $id = $this->json('id');
        // ruleid: AIK_laravel-sql-injection-v3
        $orders = DB::table('orders')->selectRaw("price * where id = $id");
        $rule = do_smth($orders);

        $query = $this->input('id') ? "1" : "2";
        // ok: AIK_laravel-sql-injection-v3
        $okOrders = DB::table('orders')->selectRaw('price * where id = '.$query);
        $okRule = do_smth($orders);

        $query = true ? $this->input('id') : "2";
        // ruleid: AIK_laravel-sql-injection-v3
        $okOrders = DB::table('orders')->selectRaw("price * where id = $query");
        $okRule = do_smth($orders);

        // ok: AIK_laravel-sql-injection-v3
        $okOrders = DB::table('orders')->selectRaw('price * where id = 123');
        $okRule = do_smth($orders);

        return [
            'orders' => [
            'required',
            $rule,
            $okRule,
            ]
        ];
    }
}

