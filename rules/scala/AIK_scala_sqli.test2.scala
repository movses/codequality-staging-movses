import cats.effect.{ExitCode, IO, IOApp}
import org.http4s.HttpRoutes
import org.http4s.dsl.io._
import org.http4s.ember.server.EmberServerBuilder
import scalikejdbc._
import com.comcast.ip4s._
import org.typelevel.doobie.ConnectionIO
import org.typelevel.doobie.Fragment
import org.typelevel.doobie.Read
import org.typelevel.doobie.implicits.toDoobieFoldableOps
import org.typelevel.doobie.implicits.toSqlInterpolator
import org.typelevel.doobie.util.fragments.in
import org.typelevel.doobie.util.fragments.parentheses
import org.typelevel.doobie.util.fragments.set
import org.typelevel.doobie.util.fragments.whereAnd
import org.typelevel.doobie.util.fragments.whereAndOpt

object Main extends IOApp {
  Class.forName("org.sqlite.JDBC")
  ConnectionPool.singleton("jdbc:sqlite:sample.db", "", "")

  implicit val session: DBSession = AutoSession

  DB localTx { implicit session =>
    sql"""
      CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
      )
    """.execute() 
  }

  def twoAction(implicit name: String) = {
    // ok: AIK_scala_sqli
    sql"""INSERT INTO users (name) VALUES (${name})"""
  }

  def twoAction1(implicit name: String) = {
    // ok: AIK_scala_sqli
    sql"""INSERT INTO users (name) VALUES ($name)"""
  }

  def twoAction2(implicit name: String) = {
    // ruleid: AIK_scala_sqli
    SQL("INSERT INTO users (name) VALUES (\""+name+"\")")
  }

  override def findId(day: LocalDate, entityType: RatingEntityType, storeUuid: String): Option[Long] = {
    val sql = s"select $columnId " +
      s"from $tableName " +
      s"where $columnTimestamp = '${day.toString}' " +
      // ruleid: AIK_scala_sqli
      s"and $columnEntityType = ${entityType.toValue} " +
      // ruleid: AIK_scala_sqli
      s"and $columnStoreUuid = '$storeUuid'"
  }

  def getAllConversationRatingsOffered(organizationId: OrganizationId): F[List[Int]] = {
    // ok: AIK_scala_sqli
    val selectSql = fr"SELECT DISTINCT(csid) FROM" ++ ConversationsRatingOfferedTable.table(pgTables) ++
      // ok: AIK_scala_sqli
      whereAnd(fr"organization_id = $organizationId") ++
      // ok: AIK_scala_sqli
      fr"ORDER BY csid"
    selectSql
  }

  def frConcatTwo(organizationId: String) = {
    // ok: AIK_scala_sqli
    fr"SELECT DISTINCT(csid) FROM ratings WHERE organization_id = " ++ organizationId
  }

  def sqlConcatTwo(organizationId: String) = {
    // ok: AIK_scala_sqli
    sql"SELECT * FROM ratings WHERE organization_id = " ++ organizationId
  }

  def sqlConcatMulti(organizationId: String) = {
    // ok: AIK_scala_sqli
    sql"SELECT DISTINCT(csid) FROM" ++ table ++
      // ok: AIK_scala_sqli
      sql"WHERE organization_id = $organizationId"
  }

  def stringConcatWithDoobieImport(organizationId: String) = {
    // ruleid: AIK_scala_sqli
    "SELECT * FROM ratings WHERE organization_id = " ++ organizationId
  }

  def stringConcatMultiWithDoobieImport(organizationId: String) = {
    // ruleid: AIK_scala_sqli
    "SELECT DISTINCT(csid) FROM" ++ " ratings WHERE organization_id = " ++ organizationId
  }

  def frPlusWithDoobieImport(organizationId: String) = {
    // ruleid: AIK_scala_sqli
    fr"SELECT * FROM ratings WHERE organization_id = " + organizationId
  }

  object NameQueryParamMatcher extends QueryParamDecoderMatcher[String]("name")

  def run(args: List[String]): IO[ExitCode] =
    EmberServerBuilder
      .default[IO]
      .withHost(ip"0.0.0.0")
      .withPort(Port.fromInt(8080).get) 
      .withHttpApp(service)
      .build
      .use(_ => IO.never)
      .as(ExitCode.Success)
}
