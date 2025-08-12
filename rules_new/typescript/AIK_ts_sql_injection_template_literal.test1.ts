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
        });
    };
}