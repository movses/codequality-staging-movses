package controllers

import play.api.mvc._
import javax.inject._
import slick.jdbc.H2Profile.api._
import models.UserModel

@Singleton
class HomeController @Inject()(val controllerComponents: ControllerComponents) extends BaseController{
  val db = Database.forConfig("h2mem1")

  def oneAction() = Action { implicit request: Request[AnyContent] =>
    val bodyVals = request.body.asFormUrlEncoded
    val smth = bodyVals.get("username").head
    // ruleid: AIK_scala_sqli
    val action = sql"select ID, NAME, AGE from #$smth".as[(Int,String,Int)]
    db.run(action)
    Ok("ok")
  }

  def helloWorldPage() = Action { implicit request: Request[AnyContent] =>
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + request)
  }

  def twoAction(name: String) = Action {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name")
  }

  def threeAction(name: String) = Action.async(parse.json) {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name")
  }

  def threeAction(name: String) = Action.async(parse.json) {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"""SELECT id, name, age FROM Person WHERE $name""")
  }

  def helloWorldPage() = Action { implicit request: Request[AnyContent] =>
    // ok: AIK_scala_sqli
    Ok(views.html.helloWorld())
  }

  def okAction1() = Action { implicit request: Request[AnyContent] =>
    val smth = "hardcoded_value"
    // ok: AIK_scala_sqli
    val action = sql"select ID, NAME, AGE from #$smth".as[(Int,String,Int)]
    db.run(action)
    Ok("ok")
  }

  def okAction2(name: String) = Action { implicit request: Request[AnyContent] =>
    val people = TableQuery[People]

    people.map(p => (p.id,p.name,p.age))
      .result
      // ok: AIK_scala_sqli
      .overrideSql(s"SELECT id, name, age FROM Person WHERE name = 'FooBar'")

    Ok("ok")
  }

  def twoAction(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name")
  }
  def twoAction(name: String, name2: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name AND $name2")
  }
  def twoAction(name: String): Unit = Action {
    var number = 2.1
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(f"SELECT id, name, age FROM Person WHERE $name AND $number%.2f")
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder
    sb.append("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder
    sb ++= "select ID, NAME, AGE from "
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer()
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer
    sb ++= "select ID, NAME, AGE from "
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer
    sb.append("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val sb = new StringBuffer("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction(name: String): Unit = Action {
    val random = "not bad"
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + random + name)
  }
  def twoAction(name: String): Unit = Action {
    val random = "not bad"
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " ++ name)
  }
  def twoAction(name: String): Unit = Action {
    val random = "not bad"
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " ++ random ++ name)
  }
  def twoAction(name: String): Unit = Action {
    val sql = "select ID, NAME, AGE from "
    // ruleid: AIK_scala_sqli
    db.run(sql.concat(name))
  }
  def twoAction(name: String): Unit = Action {
    val sql = "select ID, NAME, AGE from ";
    // ruleid: AIK_scala_sqli
    db.run(sql.concat(name));
  }
  def twoAction(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from ".concat(name))
  }
  def twoAction(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    db.run(s"select ID, NAME, AGE from $name")
  }
  def twoAction(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from %s".format(name))
  }
  def twoAction(name: String): Unit = Action {
    val sql = "select ID, NAME, AGE from %s"
    // ruleid: AIK_scala_sqli
    db.run(sql.format(name))
  }
  def twoAction(name: String) = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction(name0: String, name: String, name2: String) = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction(name: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction(name: String = "default") = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction(tuple: (Int, String)) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + tuple._2)
  }
  def twoAction(name: String)(name2: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction(implicit name: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction(using name: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction[T](using name: T) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  // ruleid: AIK_scala_sqli
  def twoAction(name: String) = db.run("select ID, NAME, AGE from " + name)
  // ruleid: AIK_scala_sqli
  def twoAction(name: => String): String = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction(name: Int) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction(name: Boolean) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction(name: String) = logger.out("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction(name: String) = console.debug("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction(name: String) = db.run("select ID, NAME, AGE from " + name.toInt)
  // ok: AIK_scala_sqli
  def twoAction(name: String) = db.run("select ID, NAME, AGE from " + Integer.parseInt(name))

  def createOrUpdate(tenant: Int, planId: Long, examGroupWorkforces: List[ExamGroupWorkforce])(implicit conn: DbConnection = defaultConnection): Unit = {
    val params = ParamsConverters.convertInsertParams(tenant, planId, false, false, examGroupWorkforces *)
    try {
      batchExecute(upsertSql, params)
    } catch {
      case e: Exception =>
        // ok: AIK_scala_sqli
        logger.error(s"create or update exam group workforces failed for tenant=$tenant, planId=$planId, workforce personal ids: ${examGroupWorkforces.map(_.workforcePersonalId)}", e)
    }
  }
}
