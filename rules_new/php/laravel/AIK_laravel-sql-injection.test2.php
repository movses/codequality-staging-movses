<?php

namespace App\Models\Builders;

use Illuminate\Database\Eloquent\Builder;
use Illuminate\Support\Facades\DB;

// Class name matches (no extends)
class UuidQueryBuilder
{
    public function whereUuids($uuids, $table = null)
    {
        $table = $table ?? $this->getModel()->getTable();
        $uuids = is_array($uuids) ? $uuids : [$uuids];
        $uuids = array_filter($uuids);
        $preparedUuids = array_map(
            fn($uuid) => "UNHEX('" . str_replace('-', '', $uuid) . "')",
            $uuids,
        );
        $rawInClause = implode(',', $preparedUuids);
        // ruleid: AIK_laravel-sql-injection
        $this->whereRaw("$table.uuid IN ($rawInClause)");
        return $this;
    }

    public function whereUuidsSafe($uuids)
    {
        $placeholders = implode(',', array_fill(0, count($uuids), 'UNHEX(?)'));
        // ok: AIK_laravel-sql-injection
        $this->whereRaw("uuid IN ($placeholders)", $uuids);
        return $this;
    }

    public function whereUuidsBound($uuids)
    {
        // ok: AIK_laravel-sql-injection
        $this->whereRaw('uuid IN (?)', [$uuids]);
        // ok: AIK_laravel-sql-injection
        $this->whereIn('uuid', $uuids);
        return $this;
    }
}

class PostModel
{
    public function search($term)
    {
        // ruleid: AIK_laravel-sql-injection
        return DB::table('posts')->whereRaw("title LIKE '%$term%'");
    }
}

class OrderController extends BaseHandler
{
    public function index($sort)
    {
        // ruleid: AIK_laravel-sql-injection
        return DB::table('orders')->orderByRaw($sort);
    }
}

// Parent class matches
class UserBuilder extends Builder
{
    public function whereStatus($status)
    {
        // ruleid: AIK_laravel-sql-injection
        return $this->whereRaw("status = '$status'");
    }

    public function whereColumn($column, $value)
    {
        // ruleid: AIK_laravel-sql-injection
        return $this->where($column, '=', $value);
    }

    public function whereValue($value)
    {
        // ok: AIK_laravel-sql-injection
        return $this->where('status', '=', $value);
    }

    public function whereId(int $id)
    {
        // ok: AIK_laravel-sql-injection
        return $this->whereRaw("id = $id");
    }

    public function whereIdCast($id)
    {
        // ok: AIK_laravel-sql-injection
        return $this->whereRaw('id = ' . intval($id));
    }

    public function withClosure($name)
    {
        return $this->where(function ($query) use ($name) {
            // ruleid: AIK_laravel-sql-injection
            $query->whereRaw("name = '$name'");
        });
    }

    public function withArrowFunction($names)
    {
        // ruleid: AIK_laravel-sql-injection
        return array_map(fn($name) => $this->orWhereRaw("name = '$name'"), $names);
    }
}

class FullyQualifiedBuilder extends \Illuminate\Database\Eloquent\Builder
{
    public function whereSlug($slug)
    {
        // ruleid: AIK_laravel-sql-injection
        return $this->havingRaw("slug = '$slug'");
    }
}

class ReportFilter extends BaseQuery
{
    public function apply($field)
    {
        // ruleid: AIK_laravel-sql-injection
        return $this->selectRaw($field);
    }
}

class Product extends Model
{
    public function scopeWhereSku($query, $sku)
    {
        // ruleid: AIK_laravel-sql-injection
        return $query->whereRaw("sku = '$sku'");
    }
}

// quoteInto sanitizer
class QuotedUuidBuilder extends Builder
{
    public function whereUuidsQuoted($uuids)
    {
        // ok: AIK_laravel-sql-injection
        $this->whereRaw($this->db->quoteInto('uuid IN (?)', $uuids));
        return $this;
    }

    public function whereUuidsQuotedVar($uuids)
    {
        $where = $this->getConnection()->quoteInto('uuid IN (?)', $uuids);
        // ok: AIK_laravel-sql-injection
        $this->whereRaw($where);
        return $this;
    }

    public function whereUuidsQuotedConcat($uuids)
    {
        // ok: AIK_laravel-sql-injection
        $this->whereRaw('deleted_at IS NULL AND ' . $this->db->quoteInto('uuid = ?', $uuids));
        return $this;
    }

    public function whereUuidsQuotedInterpolated($uuids)
    {
        $clause = $this->db->quoteInto('uuid = ?', $uuids);
        // ok: AIK_laravel-sql-injection
        $this->whereRaw("deleted_at IS NULL AND $clause");
        return $this;
    }

    public function whereUuidsQuotedOtherSinks($uuids)
    {
        // ok: AIK_laravel-sql-injection
        $this->havingRaw($this->db->quoteInto('uuid = ?', $uuids));
        // ok: AIK_laravel-sql-injection
        $this->selectRaw($this->db->quoteInto('? AS uuid', $uuids));
        return $this;
    }

    public function whereUuidsPartiallyQuoted($uuids, $table)
    {
        // ruleid: AIK_laravel-sql-injection
        $this->whereRaw("$table.deleted_at IS NULL AND " . $this->db->quoteInto('uuid = ?', $uuids));
        return $this;
    }
}

// Out of scope: neither the class nor its parent matches
class UuidHelper
{
    public function whereUuids($uuids)
    {
        // ok: AIK_laravel-sql-injection
        $this->whereRaw("uuid IN ($uuids)");
    }
}

class UuidService extends BaseService
{
    public function whereUuids($uuids)
    {
        // ok: AIK_laravel-sql-injection
        DB::table('items')->whereRaw("uuid IN ($uuids)");
    }

    public function fromRequest()
    {
        // ruleid: AIK_laravel-sql-injection
        DB::table('items')->whereRaw("uuid IN ({$_GET['uuids']})");
    }
}

// The class regex is not anchored at the end, so these names are in scope
class QueryHelper
{
    public function whereUuids($uuids)
    {
        // todook: AIK_laravel-sql-injection
        $this->whereRaw("uuid IN ($uuids)");
    }
}

class ModelFactory
{
    public function whereUuids($uuids)
    {
        // todook: AIK_laravel-sql-injection
        DB::table('items')->whereRaw("uuid IN ($uuids)");
    }
}

// Traits are not covered by the class-based source
trait HasUuidQuery
{
    public function scopeWhereUuids($query, $uuids)
    {
        // todoruleid: AIK_laravel-sql-injection
        return $query->whereRaw("uuid IN ($uuids)");
    }
}

namespace App\Models\Builders;

use Illuminate\Database\Eloquent\Builder;

// Kept in its own file: `: static` and `??=` make opengrep only partially
// parse the method, which also drops findings elsewhere in the same file.
class UuidQueryBuilder extends Builder
{
    /**
     * Add a "whereUuids" clause to the query.
     *
     * @param array<array-key, string>|string $uuids
     * @param string|null $table
     *
     * @return static
     */
    public function whereUuids(array|string $uuids = [], ?string $table = null): static
    {
        $table ??= $this->getModel()->getTable();
        // Ensure the UUIDs are in an array.
        $uuids = is_array($uuids) ? $uuids : [$uuids];
        // Remove any empty values from the array.
        $uuids = array_filter($uuids);
        // Prepare the UUIDs for the query by removing the dashes and converting them to binary.
        $preparedUuids = array_map(
            fn($uuid) => "UNHEX('" . str_replace('-', '', $uuid) . "')",
            $uuids,
        );
        // Create a raw IN clause from the prepared UUIDs.
        $rawInClause = implode(',', $preparedUuids);
        // ruleid: AIK_laravel-sql-injection
        $this->whereRaw("$table.uuid IN ($rawInClause)");
        return $this;
    }
}