package com.example.logging

import cats.effect.IO
import cats.MonadError
import com.typesafe.scalalogging.StrictLogging
import org.slf4j.MDC
import sttp.tapir.server.interceptor.exception.{ExceptionContext, ExceptionHandler}
import sttp.tapir.server.model.ValuedEndpointOutput
import sttp.model.StatusCode

import java.io.{PrintWriter, StringWriter}
import java.util.UUID

object BadExamples extends StrictLogging {

  val badTapirExceptionHandler: ExceptionHandler[IO] = new ExceptionHandler[IO] {
    override def apply(ctx: ExceptionContext)(implicit monad: MonadError[IO]): IO[Option[ValuedEndpointOutput[_]]] = {
      val sw = new StringWriter()
      val pw = new PrintWriter(sw)
// ruleid: AIK_scala_active-debug-code-printstacktrace
      ctx.e.printStackTrace(pw)

      monad.unit(Some(
        ValuedEndpointOutput(
          StatusCode.InternalServerError,
          sw.toString
        )
      ))
    }
  }

  def badPrintStackTraceToStdErr(stream: java.io.InputStream): List[String] = {
    try {
      processArchive(stream)
    } catch {
      case e: Exception =>
// ruleid: AIK_scala_active-debug-code-printstacktrace
        e.printStackTrace()
        List.empty
    }
  }

  private def fetchUser(id: String): String = ???
  private def authenticate(u: String, p: String): Unit = ???
  private def processArchive(s: java.io.InputStream): List[String] = ???
}

object GoodExamples extends StrictLogging {

  val goodTapirExceptionHandler: ExceptionHandler[IO] = new ExceptionHandler[IO] {
    override def apply(ctx: ExceptionContext)(implicit monad: MonadError[IO]): IO[Option[ValuedEndpointOutput[_]]] = {
// ok: AIK_scala_active-debug-code-printstacktrace
      logger.error("Unhandled exception on request", ctx.e)

      monad.unit(Some(
        ValuedEndpointOutput(
          StatusCode.InternalServerError,
          """{"error":"INTERNAL_ERROR"}"""
        )
      ))
    }
  }

  private def masked(value: String): String =
    if (value.length > 4) "*" * (value.length - 4) + value.takeRight(4)
    else "****"

  def goodMaskedLogging(cardNumber: String, amount: BigDecimal): Either[String, Unit] = {
    try {
      processPayment(cardNumber, amount)
      Right(())
    } catch {
      case e: Exception =>
// ok: AIK_scala_active-debug-code-printstacktrace
        logger.error("Payment failed card={} amount={}", masked(cardNumber), amount.toString, e)
        Left("PAYMENT_ERROR")
    }
  }

  trait SafeErrorHandler extends StrictLogging {

    protected def handleSafely[A](context: String)(block: => A): Either[String, A] = {
      try {
        Right(block)
      } catch {
        case e: SecurityException =>
// ok: AIK_scala_active-debug-code-printstacktrace
          logger.warn("Security violation in {}: {}", context, e.getMessage, e)
          Left("SECURITY_VIOLATION")
        case e: IllegalArgumentException =>
// ok: AIK_scala_active-debug-code-printstacktrace
          logger.warn("Invalid input in {}", context, e)
          Left("INVALID_INPUT")
        case e: Exception =>
// ok: AIK_scala_active-debug-code-printstacktrace
          logger.error("Unhandled exception in {}", context, e)
          Left("INTERNAL_ERROR")
      }
    }
  }

  class ArchiveService extends SafeErrorHandler {
    def listEntries(stream: java.io.InputStream): Either[String, List[String]] =
      handleSafely("ArchiveService.listEntries") {
// ok: AIK_scala_active-debug-code-printstacktrace
        processArchive(stream)
      }
  }

  def goodCorrelationId(stream: java.io.InputStream): Either[(String, String), List[String]] = {
    val correlationId = UUID.randomUUID().toString
    MDC.put("correlationId", correlationId)
    try {
      Right(processArchive(stream))
    } catch {
      case e: Exception =>
// ok: AIK_scala_active-debug-code-printstacktrace
        logger.error("Archive processing failed correlationId={}", correlationId, e)
        Left(("INTERNAL_ERROR", correlationId))
    } finally {
      MDC.clear()
    }
  }

  private def processArchive(s: java.io.InputStream): List[String] = ???
  private def processPayment(card: String, amount: BigDecimal): Unit = ???
}

class JsonExceptionMapper extends ExceptionMapper[Exception] {
  override def toResponse(exception: Exception): Response = {
// ruleid: AIK_scala_active-debug-code-printstacktrace
    exception.printStackTrace()
    Response.status(Response.Status.INTERNAL_SERVER_ERROR).`type`(MediaType.APPLICATION_JSON_TYPE).entity(new ErrorMessage(Response.Status.INTERNAL_SERVER_ERROR.getStatusCode, exception.toString)).build
  }
}