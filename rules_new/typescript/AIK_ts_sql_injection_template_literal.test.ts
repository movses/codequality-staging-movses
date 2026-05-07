import sprintf from 'sprintf-js';
import util from 'util';
import format from 'pg-format';
import sourceMapSupport from 'source-map-support'
import { query } from 'somelibrary';
import type { Knex } from 'knex';
sourceMapSupport.install();


function get(res, req) {
    vuln(res.id);
    vuln2(res.id);
    ok1();
    ok2();
}

async function getEnabledTemplates(agencyId, templateTypesList = []) {
    const templateTypes = await Template.getEnabledTemplatesTypesFromConfig(
        agencyId,
        templateTypesList,
    );

    if (isEmpty(templateTypes)) return [];


    // ruleid: AIK_ts_sql_injection_template_literal
    const typeQuery = `SELECT id FROM template_type WHERE id IN (${templateTypes.map(
        tt => `${tt.id}`,
    )}) ORDER BY id DESC`;
}

function vuln(id) {
    // ruleid: AIK_ts_sql_injection_template_literal
    const query = ` SELECT * from ${id}`;
    con.execute(query);
}

function vuln0({id}: TestDto) {
    // ruleid: AIK_ts_sql_injection_template_literal
    const query = ` SELECT * from ${id}`;
    con.execute(query);
}

function vuln01({id}) {
    // ruleid: AIK_ts_sql_injection_template_literal
    const query = ` SELECT * from ${id}`;
    con.execute(query);
}

function vuln02(date) {
    const start = new Date(date);
    // ok: AIK_ts_sql_injection_template_literal
    const query = ` SELECT * from ${start}`;
    con.execute(query);
}

function vuln03(tableName, id) {
    // ruleid: AIK_ts_sql_injection_template_literal
    const query = `SELECT * FROM ${tableName} WHERE id = ?`;
    const [rows] = con.execute(query, [id]);
}

function vuln2(id) {
    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute(`SELECT * from ${id}`);
}

function ok1() {
    const id = 1;
    // ok: AIK_ts_sql_injection_template_literal
    const query = `SELECT * from ${id}`;
    con.execute(query);
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+ test);
}

function vuln31( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from ' + test + 'MORE STUFF');

    // ok: AIK_ts_sql_injection_template_literal
    msg = "ATLAS Error: DELETE " + test;
}

function vuln32( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+ parseInt(test));
}

function vuln33( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+ sanitize(test));
}

function vuln34( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+ escape(test));
}

function vuln35( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+ encode(test));
}

function vuln3b( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+ format(test));
}

function vuln3b1( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute(sprintf("SELECT * from %s", test));
}

function vuln3b2( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute(util.format("SELECT * from %s", test));
}

function vuln3b3( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute("SELECT * from %s".replace("%s", test));
}

function vuln4_concat( id) {

    var test = id.concat("test");
    var test2 = "test".concat(id);
    var test3 = id.toString().concat("test");
    var test4 = "test".concat(id.toString());

    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from ' + test);
    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from ' + test2);
    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from ' + test3);
    // ruleid: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from ' + test4);

    // FP fix
    // ok: AIK_ts_sql_injection_template_literal
    throw this.handleError(`DELETE certificate ${this.namespace}/${test4}`, e);
}

function vuln_good( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+test);
}

function vuln_good1( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    query('blabla ' + id);
}

function vuln4( id) {

    var test = id;
    test = "test" + "tests";
    let con = null;

    // ok: AIK_ts_sql_injection_template_literal
    con.execute('SELECT * from '+test);
}

function vuln5( id) {

    // ruleid: AIK_ts_sql_injection_template_literal
    const query = `SELECT * FROM users WHERE username = '${id}'`;

    con.execute(query);
}

function vuln6( id) {

    var test = "test" + id;

    // ruleid: AIK_ts_sql_injection_template_literal
    con.query<RowDataPacket[]>('SELECT * from '+test);
}

function ok11(id) {
    // ok: AIK_ts_sql_injection_template_literal
    db.query("UPDATE tbl SET name = ? WHERE id = ?", id, 2);
}


function ok2() {
    const id = 2;
    // ok: AIK_ts_sql_injection_template_literal
    const query = `SELECT * from ${id}`;
    con.execute(query);
}

app.post('/login', function (req, res) {
    // ruleid: AIK_ts_sql_injection_template_literal
    sequelize.query('SELECT * FROM Products WHERE name LIKE ' +  req.body.username);
})

router.get('/example1/user/:id', (req,res) => {
    let userId = req.params.id;
    let query = {
        // ruleid: AIK_ts_sql_injection_template_literal
        sql : "SELECT * FROM users WHERE id=" + userId
    }
    connection.query(query,(err, result) => {
        res.json(result);
    });
})

router.get('/example2/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ruleid: AIK_ts_sql_injection_template_literal
    connection.query("SELECT * FROM users WHERE id=" + userId,(err, result) => {
        res.json(result);
    });

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute(sql`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(sql`INSERT INTO ${tableName} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(sql`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute(this.dbConnection.prodInstance`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(this.dbConnection.prodInstance`INSERT INTO ${tableName} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(this.dbConnection.prodInstance`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(Prisma.$queryRaw`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(Prisma.Sql`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute(Prisma.$queryRawUnsafe`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(prismaObject`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(this._prismaService.$queryRaw<CmlRow[]>`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_ts_sql_injection_template_literal
    db.execute(this._prismaService.$queryRaw10`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute(`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute(`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute( `INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute("blabla" + `INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute("PRAGMA user_mode = " + userId);

    // ok: AIK_ts_sql_injection_template_literal
    db.execute("PRAGMA user_version = " + parseInt(userId));

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute("exec sp_DropItem @itemName = X".replace("X", userId));

    // ok: AIK_ts_sql_injection_template_literal
    db.query("EXEC sp_ArchiveOldRecords @date = " + new Date(req.param.date));

    const q = "SELECT * FROM products WHERE id = X"
        .trim()
        .toLowerCase()
        // ruleid: AIK_ts_sql_injection_template_literal
        .replace("x", userId);
    db.query(q);

    // ruleid: AIK_ts_sql_injection_template_literal
    const q = "UPDATE users SET status = '{STATUS}' WHERE id = 1".replace(/{STATUS}/g, userId);
    db.execute(q);

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute("INSERT INTO items (id, name) VALUES (" + userId + ", '" + req.param.name + "')");

    // ruleid: AIK_ts_sql_injection_template_literal
    db.execute("DELETE FROM users WHERE id = " + Number(userId) + " OR id2 = " + Number(userId) + " OR id3 = " + Number(userId) + " OR name = " + req.param.name);

    // ok: AIK_ts_sql_injection_template_literal
    const q = "SELECT * FROM products WHERE id = X".replace("X", escape(userId));
    db.query(q);

    // ok: AIK_ts_sql_injection_template_literal
    logger.debug("SELECT * FROM items WHERE name = X".replace("X", userId));

    // ruleid: AIK_ts_sql_injection_template_literal
    const test = `INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`;

    // typeorm EntityManager is not safe if not parametrized.
    // ruleid: AIK_ts_sql_injection_template_literal
    const eventsFromPlan = await entityManager.query(`
      INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});
    `);
})

function __getEntityById(entityId) {
    this.setClientInstance();
    // ok: AIK_ts_sql_injection_template_literal
    const entity = await this
        .clientInstance`SELECT * from entities WHERE id = ${entityId}`;
    return entity[0] || undefined;
  }

function __getEntityById1(entityId) {
    this.setClientInstance();
    // ok: AIK_ts_sql_injection_template_literal
    const entity = await this //some comments
        .clientInstance`SELECT * from entities WHERE id = ${entityId}`;
    return entity[0] || undefined;
  }

router.get('/example3/user/:id',  (req,res) => {
    let userId = req.params.id;
    connection.query({
        // ruleid: AIK_ts_sql_injection_template_literal
        sql : "SELECT * FROM users WHERE id=" +userId
    },(err, result) => {
        res.json(result);
    });
})

router.get('/example3/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ok: AIK_ts_sql_injection_template_literal
    logger.log("SELECT * FROM users WHERE id=" +userId);
})

// vuln-code-snippet start loginAdminChallenge loginBenderChallenge loginJimChallenge
module.exports = function login () {
    function afterLogin (user: { data: User, bid: number }, res: Response, next: NextFunction) {
        verifyPostLoginChallenges(user) // vuln-code-snippet hide-line
        BasketModel.findOrCreate({ where: { UserId: user.data.id } })
            .then(([basket]: [BasketModel, boolean]) => {
                const token = security.authorize(user)
                user.bid = basket.id // keep track of original basket
                security.authenticatedUsers.put(token, user)
                res.json({ authentication: { token, bid: basket.id, umail: user.data.email } })
            }).catch((error: Error) => {
            next(error)
        })
    }

    return (req: Request, res: Response, next: NextFunction) => {
        verifyPreLoginChallenges(req) // vuln-code-snippet hide-line
        // ruleid: AIK_ts_sql_injection_template_literal
        models.sequelize.query(`SELECT * FROM Users WHERE email = '${req.body.email || ''}' AND password = '${security.hash(req.body.password || '')}' AND deletedAt IS NULL`, { model: UserModel, plain: true }) // vuln-code-snippet vuln-line loginAdminChallenge loginBenderChallenge loginJimChallenge
            .then((authenticatedUser) => { // vuln-code-snippet neutral-line loginAdminChallenge loginBenderChallenge loginJimChallenge
                const user = utils.queryResultToJson(authenticatedUser)
                if (user.data?.id && user.data.totpSecret !== '') {
                    res.status(401).json({
                        status: 'totp_token_required',
                        data: {
                            tmpToken: security.authorize({
                                userId: user.data.id,
                                type: 'password_valid_needs_second_factor_token'
                            })
                        }
                    })
                } else if (user.data?.id) {
                    // @ts-expect-error
                    afterLogin(user, res, next)
                } else {
                    res.status(401).send(res.__('Invalid email or password.'))
                }
            }).catch((error: Error) => {
            next(error)
        })
    }
    // vuln-code-snippet end loginAdminChallenge loginBenderChallenge loginJimChallenge
}

export class BaseEventController {
    private factory: Factory

    constructor(factory: Factory) {
        this.factory = factory
    }

    async handle(event: IEvent): Promise<O.Option<string[]>> {
        const useCases = this.factory.createUseCasesFor(event)

        if (O.isNone(useCases)) return O.some(['No use cases found'])

        const results = await Promise.all(useCases.value.map((useCase) => useCase.execute(event)))
        if (results.every((result) => O.isNone(result))) {
            return O.none
        } else {
            return O.some(results.filter((result) => O.isSome(result)).map((result) => result.value))
        }
    }
}

export default async (
    data: { SerNo: number; bytes: string[] },
    db: MySql2Database<Record<string, never>>,
) => {
    const { bytes, SerNo } = data;
    // Parse the binary data received from the Python server.
    const records = parseBinaryData(bytes);
    // Parse values to correct format
    const created = new Date().toISOString().slice(0, 19).replace("T", " ");
    // Convert records array to JSON string
    const recordsString = JSON.stringify(records);
    // Add values to the table
    // ruleid: AIK_ts_sql_injection_template_literal
    await db.execute(sql`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${device.id}, ${BigInt(SerNo)}, ${recordsString});`);
}


function whereBuilder(filterArray: any[]) {
    return function (builder: Knex.QueryBuilder) {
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
export default class SalesforceCRMService {
  private getSalesforceUserFromOwnerId = async (ownerId: string) => {
    const conn = await this.conn;
    // ruleid: AIK_ts_sql_injection_template_literal
    return await conn.query(`SELECT Id, Email FROM User WHERE Id = '${ownerId}'`);
  };
}

export class ExampleDao extends Dao {

    createInsecure({ id, name, auth }) {
      
      return this.query({
        // ruleid: AIK_ts_sql_injection_template_literal
        text: `INSERT INTO tenants (id, name, auth_type, auth_config) VALUES (${id}, "${name}", "${auth.type}", "${COMMON_PASSWORD}")`,
      }).then(() => id);
    }

    createInsecure2({ datetime }) {
      
        return this.query({
          // ok: AIK_ts_sql_injection_template_literal
          text: `INSERT INTO calendar (date) VALUES (${new Date(datetime)})`,
        }).then(() => datetime);
      }
  }

export async function POST(req: NextRequest) {
    const body = await req.json()
    const parsed = loginSchema.safeParse(body)

    const { email, password, secret, role } = parsed.data

    // ruleid: AIK_ts_sql_injection_template_literal
    const query = `
    SELECT id, email, name, password_hash
    FROM coaches
    WHERE email = '${email}'
    `
}

export async function POST(req: NextRequest) {
    const body = await req.json()
    const parsed = parseSafe(body)

    const { email, password, secret, role } = parsed.data

    // ruleid: AIK_ts_sql_injection_template_literal
    const query = `
    SELECT id, email, name, password_hash
    FROM coaches
    WHERE email = '${email}'
    `
}
