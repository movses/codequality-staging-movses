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
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->find('id', $tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->paginate(4, $tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->select($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->get($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->count($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->latest($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->oldest($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->implode($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->min($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->max($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->sum($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->avg($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->increment($tainted);
        // ruleid: AIK_laravel-sql-injection
        $orders = DB::table('orders')->decrement($tainted);


        // ruleid: AIK_laravel-sql-injection
        $query->whereRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->groupByRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->havingRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->orHavingRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->orderByRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->selectRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->fromRaw($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->whereNull($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereNull($tainted->field);
        // ruleid: AIK_laravel-sql-injection
        $query->whereNotNull($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->whereRowValues($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereRowValues($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->getCountForPagination($tainted->field);
        // ruleid: AIK_laravel-sql-injection
        $query->insertUsing($tainted->field, 'like', '%' . $search . '%');
        // ruleid: AIK_laravel-sql-injection
        $query->simplePaginate(4, $tainted->field);
        // ruleid: AIK_laravel-sql-injection
        $query->cursorPaginate(4, $tainted->field);
        // ruleid: AIK_laravel-sql-injection
        $query->aggregate(4, $tainted->field);
        // ruleid: AIK_laravel-sql-injection
        $query->numericAggregate(4, $tainted->field);


        // ruleid: AIK_laravel-sql-injection
        $query->whereIn($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereIn($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereNotIn($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereNotIn($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereIntegerInRaw($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereIntegerInRaw($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereIntegerNotInRaw($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereIntegerNotInRaw($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereBetweenColumns($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereBetween($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereBetweenColumns($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereNotBetween($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereNotBetweenColumns($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereNotBetween($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereNotBetweenColumns($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereNotNull($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereDate($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereDate($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereTime($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereTime($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereDay($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereDay($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereMonth($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereMonth($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereYear($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereYear($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereJsonContains($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereJsonContains($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereJsonDoesntContain($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereJsonDoesntContain($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->whereJsonLength($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhereJsonLength($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->having($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orHaving($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->havingBetween($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->value($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->pluck($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->average($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->orWhere($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->where($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->addSelect($tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->forPageBeforeId(4,5,$tainted);
        // ruleid: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,$tainted);


        $sanitized = (int)$tainted;
        // ok: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,$sanitized);
        $sanitized2 = (float)$tainted;
        // ok: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,$sanitized2);
        $sanitized3 = (bool)$tainted;
        // ok: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,$sanitized3);
        // ok: AIK_laravel-sql-injection
        $query->addSelect((int)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->addSelect(intval($tainted));
        // ok: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,(float)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,(bool)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->forPageAfterId(4,5,$tainted?'yes':'no');
        // ok: AIK_laravel-sql-injection
        $query->addSelect(real_escape_string($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(db_escape_string($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(array_map('real_escape_string', [$tainted]));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(array_map('db_escape_string', [$tainted]));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(intval($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(floatval($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect((int)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->addSelect((float)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->addSelect((double)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->addSelect((bool)$tainted);
        // ok: AIK_laravel-sql-injection
        $query->addSelect(new DateTime($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(DateTimeImmutable::createFromFormat('Y-m-d',$tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(new DateTimeImmutable($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($mysqli->real_escape_string($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($pdo->quote($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($this->db->escape($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($db->escape($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(sql_quote($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(Sql_Quote($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(sanitise_db_input($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($db->sql_quote($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($db->Sql_Quote($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(mysql_quote($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(Sql_Escape($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($db->Sql_Escape($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(filter_var($tainted, FILTER_VALIDATE_INT));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(filter_var($tainted, FILTER_VALIDATE_FLOAT));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(filter_var($tainted, FILTER_VALIDATE_BOOL));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(filter_var($tainted, FILTER_VALIDATE_BOOLEAN));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(filter_var($tainted, FILTER_SANITIZE_NUMBER_INT));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(filter_var($tainted, FILTER_SANITIZE_NUMBER_FLOAT));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(DateTime::createFromFormat('Y-m-d', $tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(SqlUtil::escape($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(date('Y-m-d', strtotime($tainted)));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(hash('sha256', $tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(tep_db_input($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(dbescape($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(mysqli_escape_string($mysqli, $tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($db->escape_value($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(date_create($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(new DateTime($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(count([$tainted]));
        // ok: AIK_laravel-sql-injection
        $query->addSelect(md5($tainted));
        // ok: AIK_laravel-sql-injection
        $query->addSelect($tainted->count());
        // ok: AIK_laravel-sql-injection
        $query->addSelect($tainted->timestamp);

        // ruleid: AIK_laravel-sql-injection
        $query->whereRaw('email = "' . $_GET['email'] . '"');
        // ruleid: AIK_laravel-sql-injection
        $query->whereRaw('email = "' . $_POST['email'] . '"');
        // ruleid: AIK_laravel-sql-injection
        $query->whereRaw('email = "' . $_COOKIE['email'] . '"');
        // ruleid: AIK_laravel-sql-injection
        $query->whereRaw('email = "' . $_REQUEST['email'] . '"');
        // ruleid: AIK_laravel-sql-injection
        $query->whereRaw('email = "' . $argv[1] . '"');
    }

    private function buildTicketQuery(Request $request, int $shopId)
    {
        return Ticket::query()
            ->whereHas('orderLineItem.order', fn ($q) => $q->where('shop_id', $shopId))
            ->when($request->get('search'), function ($query, $search) {
                $query->whereHas('orderLineItem.order.customer', function ($customerQuery) use ($search) {
                    // Raw search across name + email so partial matches on either field rank together
                    $customerQuery->whereRaw(
                    // ruleid: AIK_laravel-sql-injection
                        "(display_name LIKE '%$search%' OR default_email LIKE '%$search%')"
                    );
                });
            });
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
        return DB::table('orders')->whereRaw('some = ' . $request->input('token'));
    }
}

use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Log;
use Illuminate\Validation\Rule;

class Product extends BaseModel implements CanHaveLowLevelValidation, CanHavePrices
{

    public function scopeHideSavedProduct($query, $departmentId = null)
    {
        if (employer()) {
            $query->leftJoin('cheeky_data as pe', function ($join) use ($departmentId) {
                $join->on('pe.product_id', '=', 'products.id')
                    // ok: AIK_laravel-sql-injection
                    ->on('pe.employer_id', '=', DB::raw(employer()?->id));

                if ($departmentId) {
                    // ruleid: AIK_laravel-sql-injection
                    $join->on('pe.department_id', '=', DB::raw($departmentId));
                }
            })->whereNull('pe.id')
                ->groupBy('products.id');
        }
    }



    public function scopeSetStatusSaved($query, Employer $employer, $departmentId = null)
    {
        $query->leftJoin('cheeky_data as pe2', function ($join) use ($departmentId, $employer) {
            $join->on('pe2.product_id', '=', 'products.id');
            // ruleid: AIK_laravel-sql-injection
            $join->on('pe2.employer_id', '=', DB::select($employer->id));

            if ($departmentId) {
                // ruleid: AIK_laravel-sql-injection
                $join->on('pe2.department_id', '=', DB::unprepared($departmentId));
            }
        });
    }


}

