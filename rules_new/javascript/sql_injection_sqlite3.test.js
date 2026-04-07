import sqlite3 from 'sqlite3';
import { exec } from 'child_process';


function vuln(id) {
    const query = `SELECT * from ${id}`;
    // ruleid: AIK_node_sqli_injection_sqlite3
    con.run(query);
}

function vuln2(id) {
    // ruleid: AIK_node_sqli_injection_sqlite3
    con.get(`SELECT * from ${id}`);
}

function ok1() {
    const id = 1;
    const query = `SELECT * from ${id}`;
    // ok: AIK_node_sqli_injection_sqlite3
    con.all(query);
}
function vuln3( id) {

    var test = "test" + id;
    let con = null;

     // ruleid: AIK_node_sqli_injection_sqlite3
    con.each('SELECT * from '+test);
}

function vuln_good( id) {

    var test = "test" + id;

    // ruleid: AIK_node_sqli_injection_sqlite3
    con.exec(`SELECT * from ${test}`);
}

function vuln4( id) {

    var test = id;
    test = "test" + "tests";
    let con = null;

    // ok: AIK_node_sqli_injection_sqlite3
    con.prepare('SELECT * from '+test);
}

function ok2() {
    const id = 2;
    const query = `SELECT * from ${id}`;
    // ok: AIK_node_sqli_injection_sqlite3
    con.map(query);
}

function ok2(id) {
    // ok: AIK_node_sqli_injection_sqlite3
    db.run("UPDATE tbl SET name = ? WHERE id = ?", id, 2);
}

export function runCommand(userInput) {
    // ok: AIK_node_sqli_injection_sqlite3
    exec(`ls ${userInput}`, (err, stdout, stderr) => {
        if (err) {
            console.error(err);
            return;
        }
        console.log(stdout);
    });
}

function querySqlite(db, query) {
    return new Promise((resolve, reject) => {
        // ruleid: AIK_node_sqli_injection_sqlite3
        db.all(query, (err, rows) => {
        if (err) {
            console.error(err);
            return;
        }
        resolve(rows);
        });
    });
}

function testParseInt(req, res) {
    const userId = req.query.id;

    // ruleid: AIK_node_sqli_injection_sqlite3
    db.all("SELECT * FROM users WHERE id = " + userId, (err, rows) => {
        console.log(rows);
    });

    // ok: AIK_node_sqli_injection_sqlite3
    const safeId = parseInt(userId, 10);
    db.all("SELECT * FROM users WHERE id = " + safeId, (err, rows) => {
        console.log(rows);
    });

    // ok: AIK_node_sqli_injection_sqlite3
    db.all("SELECT * FROM users WHERE id = ?", [userId], (err, rows) => {
        console.log(rows);
    });
}
