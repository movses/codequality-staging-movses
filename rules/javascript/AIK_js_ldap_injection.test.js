import ldap from 'ldapjs';
import ldapEscape from 'ldap-escape';
import ActiveDirectory from 'activedirectory2';
import { CommonHelper } from './common/helpers';

const client = ldap.createClient({ url: 'ldap://localhost:389' });
const ad = new ActiveDirectory({ url: 'ldap://localhost:389', baseDN: 'dc=example,dc=com' });

var LDAP_BIND_DN = "cn=admin,dc=trans,dc=eu";

var LDAP_BIND_PASSWORD = "LdapAdm1n!@#Prod2024";

const LDAP_BIND_DN_SAFE = process.env.LDAP_BIND_DN;
const LDAP_BIND_PASSWORD_SAFE = process.env.LDAP_BIND_PASSWORD;

function partnersGetEntityHandler(request: any, session: any, config: any) {
  const partnerId = CommonHelper.getUUIDFromUrl(request.URL);

  // ruleid: AIK_js_ldap_injection
  var f1 = "(&(objectClass=partner)(uid=" + partnerId + "))";

  // ruleid: AIK_js_ldap_injection 
  var f2 = `(&(objectClass=partner)(uid=${partnerId}))`;

  // ruleid: AIK_js_ldap_injection
  var f3 = "(&(objectClass=user)(cn=" + partnerId + "))";

  // ruleid: AIK_js_ldap_injection 
  var f4 = "(sAMAccountName=" + partnerId + ")";

  // ruleid: AIK_js_ldap_injection 
  var f5 = `(mail=${partnerId})`;

  // ok: AIK_js_ldap_injection 
  const safeId = ldapEscape.filter`${partnerId}`;
  var safe = `(&(objectClass=partner)(uid=${safeId}))`;

  // ok: AIK_js_ldap_injection 
  var hardcoded = "(&(objectClass=partner)(uid=svc-account))";

  // ok: AIK_js_ldap_injection 
  var notLdap = "hello " + partnerId + " world";

  // ok: AIK_js_ldap_injection 
  var filterName = "some-non-ldap-string-" + partnerId;

  // ok: AIK_js_ldap_injection
  var unrelated = "(foo=" + partnerId + ")";

  // ok: AIK_js_ldap_injection
  var sqlLike = "SELECT * FROM users WHERE id=" + partnerId;
}

function searchVulnerable(req: any) {
  const username = req.body.username;

  // ruleid: AIK_js_ldap_injection
  client.search('dc=example,dc=com', { filter: `(uid=${username})` }, (err, res) => {});

  // ruleid: AIK_js_ldap_injection
  client.search('dc=example,dc=com', { filter: '(uid=' + username + ')' }, (err, res) => {});

  const opts = { filter: req.params.rawFilter };
  // ruleid: AIK_js_ldap_injection
  client.search('dc=example,dc=com', opts, (err, res) => {});
}

function searchSafe(req: any) {
  const safeUser = ldapEscape.filter`${req.body.username}`;

  // ok: AIK_js_ldap_injection
  client.search('dc=example,dc=com', { filter: `(uid=${safeUser})` }, (err, res) => {});

  // ok: AIK_js_ldap_injection
  client.search('dc=example,dc=com', { filter: '(objectClass=person)' }, (err, res) => {});
}

function dnSinkVulnerable(req: any) {
  // ruleid: AIK_js_ldap_injection
  client.bind(req.body.dn, req.body.password, (err) => {});

  // ruleid: AIK_js_ldap_injection
  client.del(req.params.targetDn, (err) => {});

  // ruleid: AIK_js_ldap_injection
  client.modify(req.query.userDn, [], (err) => {});

  // ruleid: AIK_js_ldap_injection
  client.add(`cn=${req.body.cn},dc=example,dc=com`, {}, (err) => {});
}

function dnSinkSafe(req: any) {
  const safeDn = ldapEscape.dn`cn=${req.body.cn},dc=example,dc=com`;

  // ok: AIK_js_ldap_injection
  client.bind(safeDn, req.body.password, (err) => {});

  // ok: AIK_js_ldap_injection
  client.bind('cn=admin,dc=example,dc=com', 'secret', (err) => {});
}

function adVulnerable(req: any) {
  // ruleid: AIK_js_ldap_injection
  ad.findUsers(req.body.query, (err, users) => {});

  // ruleid: AIK_js_ldap_injection
  ad.findGroups(req.query.groupFilter, (err, groups) => {});

  // ruleid: AIK_js_ldap_injection
  ad.isUserMemberOf(req.body.user, req.body.group, (err, isMember) => {});
}

function adSafe(req: any) {
  const safeQuery = ldapEscape.filter`${req.body.query}`;

  // ok: AIK_js_ldap_injection
  ad.findUsers(safeQuery, (err, users) => {});

  // ok: AIK_js_ldap_injection
  ad.findUsers('(&(objectClass=user)(sAMAccountType=805306368))', (err, users) => {});
}