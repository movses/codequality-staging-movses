import sprintf from 'sprintf-js';
import util from 'util';
import format from 'pg-format';
import sourceMapSupport from 'source-map-support'
import { query } from 'somelibrary';
import { Knex } from 'knex';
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


    // ruleid: AIK_node_sqli_injection
    const typeQuery = `SELECT id FROM template_type WHERE id IN (${templateTypes.map(
        tt => `${tt.id}`,
    )}) ORDER BY id DESC`;
}

function vuln(id) {
    // ruleid: AIK_node_sqli_injection
    const query = ` SELECT * from ${id}`;
    con.execute(query);
}

function vuln(date) {
    const start = new Date(date);
    // ok: AIK_node_sqli_injection
    const query = ` SELECT * from ${start}`;
    con.execute(query);
}

function vuln(tableName, id) {
    // ruleid: AIK_node_sqli_injection
    const query = `SELECT * FROM ${tableName} WHERE id = ?`;
    const [rows] = connection.execute(query, [id]);
}


function vuln(tableName, id) {
	
	// we don't want to flag stuff that has mixed cases
    // ok: AIK_node_sqli_injection
    const query = `Select all the things`;
    console.log(query);
}

function vuln2(id) {
    // ruleid: AIK_node_sqli_injection
    con.execute(`SELECT * from ${id}`);
}

function vuln3Function({ id, name, address, loves_food }) {
    return this.query({
	  // ruleid: AIK_node_sqli_injection
      text: `INSERT INTO users (id, name, address, loves_food) VALUES (${id}, "${name}", "${address}", "${loves_food}")`,
    }).then(() => id);
}


function vuln2(id) {
    my_id = parseInt(id);
    // ok: AIK_node_sqli_injection
    con.execute(`SELECT * from ${my_id}`);
}


function vuln2(id) {
    my_id = id;
    // ruleid: AIK_node_sqli_injection
    con.execute(`SELECT * from ${my_id}`);
}


function ok1() {
    const id = 1;
    // ok: AIK_node_sqli_injection
    const query = `SELECT * from ${id}`;
    con.execute(query);
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from '+ test);
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test + 'MORE STUFF');

    // ok: AIK_node_sqli_injection
    msg = "ATLAS Error: DELETE " + test;
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+ parseInt(test));
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+ sanitize(test));
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+ escape(test));
}

function vuln3( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+ encode(test));
}

function vuln3b( id) {

    var test = "test" + id;
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+ format(test));
}

function vuln3b( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_node_sqli_injection
    con.execute(sprintf("SELECT * from %s", test));
}

function vuln3b( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_node_sqli_injection
    con.execute(util.format("SELECT * from %s", test));
}

function vuln3b( id) {

    var test = "test" + id;
    let con = null;

    // ruleid: AIK_node_sqli_injection
    con.execute("SELECT * from %s".replace("%s", test));
}

function vuln4_concat( id) {

    var test = id.concat("test");
    var test2 = "test".concat(id);
    var test3 = id.toString().concat("test");
    var test4 = "test".concat(id.toString());

    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test);
    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test2);
    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test3);
    // ruleid: AIK_node_sqli_injection
    con.execute('SELECT * from ' + test4);
}

function vuln_good( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+test);
}

function vuln_good( id) {

    var test = "test" + parseInt(id);
    let con = null;

    // ok: AIK_node_sqli_injection
    query('blabla ' + id);
}

function vuln4( id) {

    var test = id;
    test = "test" + "tests";
    let con = null;

    // ok: AIK_node_sqli_injection
    con.execute('SELECT * from '+test);
}

function vuln5( id) {

    // ruleid: AIK_node_sqli_injection
    const query = `SELECT * FROM users WHERE username = '${id}'`;

    con.execute(query);
}

function vuln6( id) {

    var test = "test" + id;

    // ruleid: AIK_node_sqli_injection
    con.query<RowDataPacket[]>('SELECT * from '+test);
}

function ok1(id) {
    // ok: AIK_node_sqli_injection
    db.query("UPDATE tbl SET name = ? WHERE id = ?", id, 2);
}


function ok2() {
    const id = 2;
    // ok: AIK_node_sqli_injection
    const query = `SELECT * from ${id}`;
    con.execute(query);
} 

app.post('/login', function (req, res) {
    // ruleid: AIK_node_sqli_injection
    sequelize.query('SELECT * FROM Products WHERE name LIKE ' +  req.body.username);
  })

router.get('/example1/user/:id', (req,res) => {
    let userId = req.params.id;
    let query = {
        // ruleid: AIK_node_sqli_injection
        sql : "SELECT * FROM users WHERE id=" + userId
    }
    connection.query(query,(err, result) => {
        res.json(result);
    });
})

router.get('/example2/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ruleid: AIK_node_sqli_injection
    connection.query("SELECT * FROM users WHERE id=" + userId,(err, result) => {
        res.json(result);
    });

    // ruleid: AIK_node_sqli_injection
    db.execute(sql`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(sql`INSERT INTO ${tableName} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(sql`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);

    // ruleid: AIK_node_sqli_injection
    db.execute(this.dbConnection.prodInstance`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(this.dbConnection.prodInstance`INSERT INTO ${tableName} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(this.dbConnection.prodInstance`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(Prisma.$queryRaw`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(Prisma.Sql`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_node_sqli_injection
    db.execute(Prisma.$queryRawUnsafe`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(prismaObject`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(this._prismaService.$queryRaw<CmlRow[]>`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ok: AIK_node_sqli_injection
    db.execute(this._prismaService.$queryRaw10`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_node_sqli_injection
    db.execute( `INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_node_sqli_injection
    db.execute("blabla" + `INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_node_sqli_injection
    const test = `INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`;

    // ruleid: AIK_node_sqli_injection
    db.execute(`INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);
    // ruleid: AIK_node_sqli_injection
    db.execute(`INSERT INTO tableName (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});`);

    // typeorm EntityManager is not safe if not parametrized.
    // ruleid: AIK_node_sqli_injection
    const eventsFromPlan = await entityManager.query(`
      INSERT INTO ${sql.raw(tableName)} (created, gpsDeviceID, serNo, records)
        VALUES (${created}, ${userId}, ${SerNo}, ${recordsString});
    `);
})

function __getEntityById(entityId) {
    this.setClientInstance();
    // ok: AIK_node_sqli_injection
    const entity = await this
        .clientInstance`SELECT * from entities WHERE id = ${entityId}`;
    return entity[0] || undefined;
  }

function __getEntityById(entityId) {
    this.setClientInstance();
    // ok: AIK_node_sqli_injection
    const entity = await this //some comments
        .clientInstance`SELECT * from entities WHERE id = ${entityId}`;
    return entity[0] || undefined;
  }

router.get('/example3/user/:id',  (req,res) => {
    let userId = req.params.id;
    connection.query({
        // ruleid: AIK_node_sqli_injection
        sql : "SELECT * FROM users WHERE id=" +userId
    },(err, result) => {
        res.json(result);
    });
})

router.get('/example3/user/:id',  (req,res) => {
    let userId = req.params.id;
    // ok: AIK_node_sqli_injection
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
        // ruleid: AIK_node_sqli_injection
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

function whereBuilder(filterArray: any[]) {
    return function (builder: Knex.QueryBuilder) {
        filterArray.forEach((filter) => {
            const [field, value] = filter.split(':');
            const columnName = `view_detailed_address_info.${field}`;

            // ruleid: AIK_node_sqli_injection
            builder.whereRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ok: AIK_node_sqli_injection
            builder.whereRaw(`< ?::date + INTERVAL '1 day'`, [columnName]);
            // ok: AIK_node_sqli_injection
            builder.whereRaw(`test < ?::date + INTERVAL '1 day'`, "sdlf");
            // ruleid: AIK_node_sqli_injection
            builder.raw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_node_sqli_injection
            builder.havingRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_node_sqli_injection
            builder.orderByRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_node_sqli_injection
            builder.groupByRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_node_sqli_injection
            builder.orWhereRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
            // ruleid: AIK_node_sqli_injection
            builder.joinRaw(`${columnName} < ?::date + INTERVAL '1 day'`, [dateValue]);
        });
    };
}

function POST(req: NextRequest) {
    const body = await req.json()
    const parsed = loginSchema.safeParse(body)

    const { email, password, secret, role } = parsed.data

    // ruleid: AIK_node_sqli_injection
    const query = `
    SELECT id, email, name, password_hash
    FROM coaches
    WHERE email = '${email}'
    `
}

function POST(req: NextRequest) {
    const body = await req.json()
    const parsed = parseSafe(body)

    const { email, password, secret, role } = parsed.data

    // ruleid: AIK_node_sqli_injection
    const query = `
    SELECT id, email, name, password_hash
    FROM coaches
    WHERE email = '${email}'
    `
}

import sqlite3 from 'sqlite3';
import { exec } from 'child_process';


function vuln(id) {
    // ruleid: AIK_node_sqli_injection
    const query = `SELECT * from ${id}`;
    con.run(query);
}

function vuln2(id) {
    // ruleid: AIK_node_sqli_injection
    con.get(`SELECT * from ${id}`);
}

function ok1() {
    const id = 1;
    const query = `SELECT * from ${id}`;
    // ok: AIK_node_sqli_injection
    con.all(query);
}
function vuln3( id) {

    var test = "test" + id;
    let con = null;

     // ruleid: AIK_node_sqli_injection
    con.each('SELECT * from '+test);
}

function vuln_good( id) {

    var test = "test" + id;

    // ruleid: AIK_node_sqli_injection
    con.exec(`SELECT * from ${test}`);
}

function vuln4( id) {

    var test = id;
    test = "test" + "tests";
    let con = null;

    // ok: AIK_node_sqli_injection
    con.prepare('SELECT * from '+test);
}

function ok2() {
    const id = 2;
    const query = `SELECT * from ${id}`;
    // ok: AIK_node_sqli_injection
    con.map(query);
}

function ok2(id) {
    // ok: AIK_node_sqli_injection
    db.run("UPDATE tbl SET name = ? WHERE id = ?", id, 2);
}

export function runCommand(userInput) {
    // ok: AIK_node_sqli_injection
    exec(`ls ${userInput}`, (err, stdout, stderr) => {
        if (err) {
            console.error(err);
            return;
        }
        console.log(stdout);
    });
}

function testParseInt(req, res) {
    const userId = req.query.id;

    // ruleid: AIK_node_sqli_injection
    db.all("SELECT * FROM users WHERE id = " + userId, (err, rows) => {
        console.log(rows);
    });

    const safeId = parseInt(userId, 10);
    // ok: AIK_node_sqli_injection
    db.all("SELECT * FROM users WHERE id = " + safeId, (err, rows) => {
        console.log(rows);
    });

    // ok: AIK_node_sqli_injection
    db.all("SELECT * FROM users WHERE id = ?", [userId], (err, rows) => {
        console.log(rows);
    });

    // ruleid: AIK_node_sqli_injection
    db.execute("DELETE FROM users WHERE id = " + Number(userId) + " OR id2 = " + Number(userId) + " OR id3 = " + Number(userId) + " OR name = " + req.query.name);
}

