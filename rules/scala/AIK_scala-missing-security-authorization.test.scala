package io.snyk.woof.server

import javax.annotation.security.{DenyAll, PermitAll, RolesAllowed}
import javax.ws.rs._
import javax.ws.rs.core.MediaType

@Path("unzip")
class UnzipResource {

  // ruleid: AIK_scala-missing-security-authorization
  @POST
  def unzip(data: String): String = data

  // ruleid: AIK_scala-missing-security-authorization
  @GET
  def list(): String = "list"
}

@Path("roles-on-method")
class RolesOnMethodResource {

  // ok: AIK_scala-missing-security-authorization
  @RolesAllowed(Array("ADMIN"))
  @POST
  def create(data: String): String = data

  // ok: AIK_scala-missing-security-authorization
  @RolesAllowed(Array("USER", "ADMIN"))
  @GET
  def read(): String = "ok"
}

@Path("public")
class PublicResource {

  // ruleid: AIK_scala-missing-security-authorization
  @PermitAll
  @GET
  def healthCheck(): String = "ok"
}

@Path("deny")
class DenyResource {

  // ok: AIK_scala-missing-security-authorization
  @DenyAll
  @DELETE
  def dangerousDelete(): String = "nope"
}

@Path("admin")
@RolesAllowed(Array("ADMIN"))
class AdminResource {

  // ok: AIK_scala-missing-security-authorization
  @POST
  def adminCreate(data: String): String = data

  // ok: AIK_scala-missing-security-authorization
  @GET
  def adminRead(): String = "ok"
}

@Path("open")
@PermitAll
class OpenResource {

  // ruleid: AIK_scala-missing-security-authorization
  @GET
  def openEndpoint(): String = "public"
}

@Path("deprecated")
@DenyAll
class DeprecatedResource {

  // ok: AIK_scala-missing-security-authorization
  @POST
  def oldEndpoint(data: String): String = data
}

@Path("mixed")
class MixedResource {

  // ok: AIK_scala-missing-security-authorization
  @RolesAllowed(Array("ADMIN"))
  @DELETE
  def secureDelete(): String = "gone"

  // ruleid: AIK_scala-missing-security-authorization
  @GET
  def unsecuredGet(): String = "oops"
}