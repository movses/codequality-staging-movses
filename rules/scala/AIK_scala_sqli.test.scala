package controllers

import play.api.mvc._
import javax.inject._
import slick.jdbc.H2Profile.api._
import models.UserModel

@Singleton
class HomeController @Inject()(val controllerComponents: ControllerComponents) extends BaseController{
  val db = Database.forConfig("h2mem1")

  def removeUsersFrom(experimentId: String, userIds: Set[String]): Task[Unit] =
    // ok: AIK_scala_sqli
    ZIO.attemptBlocking(userIds.foreach(userId => kvStore.delete(s"$experimentId/$userId")))

  def threeAction(name: String) = Action.async(parse.json) {
    // ok: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"blabla id, name, age FROM Person WHERE $name")
  }

  def incrementHigh(campaignId: Long, user: String)(implicit crmIntegration: CRMIntegrationEnum): Future[Any] = {
    db.run(
    // ruleid: AIK_scala_sqli
      sql"""update "PushProgress" set "HIGH" = "HIGH" + 1, "SUCCESS" = "SUCCESS" + 1 where "PushProgress"."CAMPAIGN_ID" and "PushProgress"."USER" = ${user} and "PushProgress"."CRM" = ${crmIntegration.toString}""".asUpdate
    )
  }

  def incrementHigh1(campaignId: Long, user: String)(implicit crmIntegration: CRMIntegrationEnum): Future[Any] = {
    db.run(
    // ruleid: AIK_scala_sqli
      sql"""update ${campaignId} and  ${user} and ${crmIntegration.toString}""".asUpdate
    )
  }

  def incrementHigh2(campaignId: Long, user: String)(implicit crmIntegration: CRMIntegrationEnum): Future[Any] = {
    db.run(
    // ruleid: AIK_scala_sqli
      s"""update "PushProgress" set "HIGH" = "HIGH" + 1, "SUCCESS" = "SUCCESS" + 1 where "PushProgress"."CAMPAIGN_ID" = ${campaignId} and "PushProgress"."USER" = ${user} and "PushProgress"."CRM" = ${crmIntegration.toString}""".asUpdate
    )
  }
  def incrementHigh3(campaignId: Long, user: String)(implicit crmIntegration: CRMIntegrationEnum): Future[Any] = {
    db.run(
    // ruleid: AIK_scala_sqli
      s"""update ${campaignId} and  ${user} and ${crmIntegration.toString}""".asUpdate
    )
  }
  def incrementHigh4(campaignId: Long, user: String)(implicit crmIntegration: CRMIntegrationEnum): Future[Any] = {
    db.run(
    // ruleid: AIK_scala_sqli
      s"update ${campaignId} and  ${user} and ${crmIntegration.toString}".asUpdate
    )
  }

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

  def threeAction1(name: String) = Action.async(parse.json) {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name")
  }

  def threeAction1(name: String, lastName: String) = Action.async(parse.json) {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"""SELECT id, name, age FROM Person WHERE $name""")
  }

  def threeAction3(name: String) = Action.async(parse.json) {
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(
      s"""
         |SELECT id, name, age FROM Person WHERE // ruleid: AIK_scala_sqli
         |$name""".stripMargin)
  }

  def threeAction4(name: String) = Action.async(parse.json) {
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(
      s"""
         |SELECT id, // ruleid: AIK_scala_sqli
         |name, age FROM Person WHERE $name""".stripMargin)
  }

  def helloWorldPage2() = Action { implicit request: Request[AnyContent] =>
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

  def twoAction1(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name")
  }
  def twoAction2(name: String, name2: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(s"SELECT id, name, age FROM Person WHERE $name AND $name2")
  }
  def twoAction3(name: String): Unit = Action {
    var number = 2.1
    // ruleid: AIK_scala_sqli
    people.map(p => (p.id,p.name,p.age)).result.overrideSql(f"SELECT id, name, age FROM Person WHERE $name AND $number%.2f")
  }
  def twoAction4(name: String): Unit = Action {
    val sb = new StringBuilder
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction5(name: String): Unit = Action {
    val sb = new StringBuilder
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(name)
    db.run(sb.toString())
  }
  def twoAction6(name: String): Unit = Action {
    val sb = new StringBuilder
    sb.append("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction7(name: String): Unit = Action {
    val sb = new StringBuilder
    sb ++= "select ID, NAME, AGE from "
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction8(name: String): Unit = Action {
    val sb = new StringBuilder
    sb ++= "select ID, NAME, AGE from "
    sb ++= "table where "
    sb ++= "id = 2 "
    sb ++= "and "
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction81(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction9(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction10(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction11(name: String): Unit = Action {
    val sb = new StringBuilder("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction12(name: String): Unit = Action {
    val sb = new StringBuffer
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction13(name: String): Unit = Action {
    val sb = new StringBuffer()
    // ruleid: AIK_scala_sqli
    sb.append("select ID, NAME, AGE from ").append(name)
    db.run(sb.toString())
  }
  def twoAction14(name: String): Unit = Action {
    val sb = new StringBuffer
    sb ++= "select ID, NAME, AGE from "
    // ruleid: AIK_scala_sqli
    sb ++= name
    db.run(sb.toString())
  }
  def twoAction15(name: String): Unit = Action {
    val sb = new StringBuffer
    sb.append("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction16(name: String): Unit = Action {
    val sb = new StringBuffer("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(" ").append(name)
    db.run(sb.toString())
  }
  def twoAction17(name: String): Unit = Action {
    val sb = new StringBuffer("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction18(name: String): Unit = Action {
    val sb = new StringBuffer("select ID, NAME, AGE from ")
    // ruleid: AIK_scala_sqli
    sb.append(name)
    db.run(sb.toString())
  }
  def twoAction19(name: String): Unit = Action {
    val random = "not bad"
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + random + name)
  }
  def twoAction20(name: String): Unit = Action {
    val random = "not bad"
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " ++ name)
  }
  def twoAction21(name: String): Unit = Action {
    val random = "not bad"
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " ++ random ++ name)
  }
  def twoAction22(name: String): Unit = Action {
    val sql = "select ID, NAME, AGE from "
    // ruleid: AIK_scala_sqli
    db.run(sql.concat(name))
  }
  def twoAction23(name: String): Unit = Action {
    val sql = "select ID, NAME, AGE from ";
    // ruleid: AIK_scala_sqli
    db.run(sql.concat(name));
  }
  def twoAction24(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from ".concat(name))
  }
  def twoAction25(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    db.run(s"select ID, NAME, AGE from $name")
  }
  def twoAction26(name: String): Unit = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from %s".format(name))
  }
  def twoAction27(name: String): Unit = Action {
    val sql = "select ID, NAME, AGE from %s"
    // ruleid: AIK_scala_sqli
    db.run(sql.format(name))
  }
  def twoAction28(name: String) = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction29(name0: String, name: String, name2: String) = Action {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction30(name: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction31(name: String = "default") = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction32(tuple: (Int, String)) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + tuple._2)
  }
  def twoAction33(name: String)(name2: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction34(implicit name: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction35(using name: String) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  def twoAction36[T](using name: T) = {
    // ruleid: AIK_scala_sqli
    db.run("select ID, NAME, AGE from " + name)
  }
  // ruleid: AIK_scala_sqli
  def twoAction37(name: String) = db.run("select ID, NAME, AGE from " + name)
  // ruleid: AIK_scala_sqli
  def twoAction38(name: => String): String = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction39(name: Int) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction40(name: Boolean) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction41(name: DateTime) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction42(name: LocalDate) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction43(name: UUID) = db.run("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction44(name: String) = logger.out("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction45(name: String) = console.debug("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction46(name: String) = debug("select ID, NAME, AGE from " + name)
  // ok: AIK_scala_sqli
  def twoAction47(name: String) = debug(s"select ID, NAME, AGE from $name")
  // ok: AIK_scala_sqli
  def twoAction48(name: String) = db.run("select ID, NAME, AGE from " + name.toInt)
  // ok: AIK_scala_sqli
  def twoAction49(name: String) = db.run("select ID, NAME, AGE from " + Integer.parseInt(name))
  // ok: AIK_scala_sqli
  def twoAction50(options: Option[Int]) = db.run("select ID, NAME, AGE from " + options.get)
  // ok: AIK_scala_sqli
  def twoAction51(uuid: NonEmptySet[UUID]) = db.run("select ID, NAME, AGE from " + uuid)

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

  def searchOrganisationDeletedConversations(query: String)(implicit
      dalCtx: DALContext[_]
  ): (List[DeletedConversation], Boolean) = {
    val statement = dalCtx.prepareStatement(
      s"""SELECT id, subject, created_at, updated_at, deleted_at
         | FROM conversations c
         | WHERE organisation_id = ? AND subject LIKE ?
         | ORDER BY deleted_at DESC
         | LIMIT ? OFFSET ?""".stripMargin
    )
    statement.setString(1, organisationId) // ok: AIK_scala_sqli
    statement.setString(2, s"%$query%")
  }

  def fillFactor(tableName: String, fieldName: String, fillValue: Double)
              (implicit stmt: Statement): Unit = {
    logger.info(s"DS: Filling $fieldName with a value of $fillValue")
    val (_, queryCountContent) = crudOps.getResults(
      s"""SELECT COUNT(*) // ruleid: AIK_scala_sqli
         |FROM $tableName;""".stripMargin)
    val numberOfRows = queryCountContent.head.head.toInt
  }

  def applyFactorWeight(
  tableName: String,
  factorColumnName: String,
  weightColumnName: String)
  (implicit stmt: Statement): Unit = {

    val weightedColumn = factorColumnName + weightedSuffix

    stmt.execute(
      // ok: AIK_scala_sqli
      s"""ALTER TABLE $tableName
      |ADD $weightedColumn DOUBLE;
      |""".stripMargin)

    stmt.execute(
      // ruleid: AIK_scala_sqli
      s"""UPDATE $tableName // ruleid: AIK_scala_sqli
      |SET $weightedColumn = (${weightColumnName} * ${factorColumnName})
      |""".stripMargin
    )
  }

  def normaliseFactor(
  tableName: String,
  fieldName: String,
  useUnitConfigId: Boolean = false,
  toMaximise: Boolean = true)
  (implicit stmt: Statement): Unit = {
    logger.info(s"DS: Normalising $fieldName...")

    val fField = fieldName + fSuffix
    val zField = fieldName + zSuffix
    val pField = fieldName + pSuffix

    stmt.execute(
      s"""ALTER TABLE $tableName
      ADD $zField DOUBLE;
      """.stripMargin)
    stmt.execute(
      s"""ALTER TABLE $tableName
      ADD $pField DOUBLE;
      """.stripMargin)

    if (useUnitConfigId) {
      // Prb score
      stmt.execute(
        s"""
        UPDATE // ruleid: AIK_scala_sqli
        $tableName // ruleid: AIK_scala_sqli
        SET $zField = (SELECT ZSCORE FROM (WITH STATS AS // ruleid: AIK_scala_sqli
        (SELECT AVG($fieldName) AS avg_field, // ruleid: AIK_scala_sqli
        STDDEV_POP($fieldName) AS std_field // ruleid: AIK_scala_sqli
        FROM $tableName // ruleid: AIK_scala_sqli
        WHERE $fieldName != (0.0e1/0.0e1)) // ruleid: AIK_scala_sqli
        SELECT ${F.unitConfigId}, ${F.quarter}, ($fField - stats.avg_field) / stats.std_field AS ZSCORE // ruleid: AIK_scala_sqli
        FROM STATS, $tableName) AS temp WHERE temp.${F.unitConfigId} = $tableName.${F.unitConfigId} // ruleid: AIK_scala_sqli
        AND temp.${F.quarter} = $tableName.${F.quarter})
        """.stripMargin)
    }
  }

  def updateOrderPaymentRegistration(immutableUserId: String, orderId: Long, orderPaymentRegistration: OrderPaymentRegistration): Boolean = {
    examCandidateOrderDao.inTransaction { implicit conn =>
      if (!examCandidateOrderDao.updateOrderPaymentRegistration(immutableUserId, orderId, orderPaymentRegistration)) {
        // ok: AIK_scala_sqli
        ResourceNotFoundException(s"Could not update Exam Candidate with immutable user id $immutableUserId or order with $orderId or right status")
        // ok: AIK_scala_sqli
        Defects.bugFound(s"Could not update Exam Candidate with immutable user id $immutableUserId or order with $orderId or right status")
        // ok: AIK_scala_sqli
        new Exception(s"Could not update Exam Candidate with immutable user id $immutableUserId or order with $orderId or right status")
      }
    }
  }

  def getModulsFullNameForApi(id: Int): String = {
    val db = dbSetup()
    try {
      val test = db.run(
        // ok: AIK_scala_sqli
        sql"""select manufacturer from panel where id= ${id}""".as[String]
      )
      val result = Await.result(test, 10.seconds)
      val test2 = db.run(
        // ok: AIK_scala_sqli
        sql"""select model_number from panel where id= ${id}""".as[String])
    }
  }

  def getUploadersRegionsAndBuckets(uploaderIds: Seq[String])(implicit dalCtx: DALContext[_]): List = {
    val statement = dalCtx.prepareStatement(
      s"""SELECT DISTINCT uploader_id, storage_region, bucket_name
         | FROM attachments
         // ok: AIK_scala_sqli
         | WHERE uploader_id ${DbUtil.generateInStatementFor(uploaderIds.size)}""".stripMargin
    )
  }

  def getUsersCallableOnStream(userIds: Seq[UserId])(implicit dalCtx: DALContext[_]): Map[UserId, Boolean] = {
    // ok: AIK_scala_sqli
    val statement = dalCtx.prepareStatement(s"SELECT id, callable_on_stream FROM users WHERE id ${DbUtil.generateInStatementFor(userIds.length)}")
  }

  def handlePotentialDuplicates(transfer: CheckTransferEntity): CheckTransferEntity = {
    Try {
      val potentialDuplicates = checkTransferRepository.findByCheckInfo(routingNumber = transfer.routingNumber.get
      ).filter(_.dateProcessed.isAfter(DateTime.now.minusDays(10)))
      if(potentialDuplicates.nonEmpty) {
        transfer.copy(statusId = RecordStatus.ERROR.getValue)
      } else transfer
    }
      .onFailure(logger.error(s"Unexpected error thrown when trying to handle potential duplicates for " +
        // ok: AIK_scala_sqli
        s"check transfer for loan ${transfer.firstInvoiceNumber.getOrElse("UNKNOWN")} with " +
        // ok: AIK_scala_sqli
        s"amount ${transfer.remittanceAmount}.", _))
      .getOrElse(transfer)
  }

  def confirmStepRoute(digitalWelcomeCallId: UUID): String =
    // ok: AIK_scala_sqli
    s"/v1/digital-welcome-call/$digitalWelcomeCallId/confirm-step"

}
