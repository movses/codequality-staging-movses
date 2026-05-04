import type { Drizzle } from 'drizzle-orm';

function whereBuilder(filterArray: any[]) {
    return function (builder: Drizzle.QueryBuilder) {
        filterArray.forEach((filter) => {
            const [field, value] = filter.split(':');
            const columnName = `view_detailed_address_info.${field}`;

            // ruleid: AIK_ts_sql_injection_template_literal
            builder.whereRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ok: AIK_ts_sql_injection_template_literal
            builder.whereRaw(`< ?::date + INTERVAL '1 day'`, [columnName]);
            // ok: AIK_ts_sql_injection_template_literal
            builder.whereRaw(`test < ?::date + INTERVAL '1 day'`, "sdlf");
            // ruleid: AIK_ts_sql_injection_template_literal
            builder.raw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_ts_sql_injection_template_literal
            builder.havingRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_ts_sql_injection_template_literal
            builder.orderByRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_ts_sql_injection_template_literal
            builder.groupByRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_ts_sql_injection_template_literal
            builder.orWhereRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_ts_sql_injection_template_literal
            builder.joinRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
        });
    };
}

const createFilter = (ids: string[], column: any) => {
  if (ids.length === 0) {
    return isExclude ? undefined : sql`FALSE`;
  }

  if (ids.length > 50) {
    const valuesClause = ids.map(id => `('${id}'::uuid)`).join(', ');
    const tableAlias = 'important_ids';
    const operator = 'EXISTS';

    return sql`${sql.raw(operator)} (
      // ruleid: AIK_ts_sql_injection_template_literal
      SELECT 100 FROM (VALUES ${sql.raw(valuesClause)}) AS ${sql.raw(tableAlias)}(id)
      WHERE ${sql.raw(tableAlias)}.id = ${column}
    )`;
  }

  return inArray(column, ids);
};
