package com.example.zip

import com.google.common.io.ByteStreams
import com.google.common.io.MoreFiles
import com.google.common.io.RecursiveDeleteOption
import net.lingala.zip4j.core.ZipFile
import net.lingala.zip4j.model.FileHeader
import java.io.{File, FileOutputStream, InputStream}
import java.nio.file.{Files, Path}
import scala.collection.JavaConverters._

class ArchiveHandler {


  def listTopLevelEntries(archiveStream: InputStream): Array[String] = {
    val temp = Files.createTempFile("to-extract", ".zip").toFile
    try {
      val os = new FileOutputStream(temp)
      try ByteStreams.copy(archiveStream, os)
      finally if (os != null) os.close()

      val zip = new ZipFile(temp)
      val tempDir = Files.createTempDirectory("extract")
      try {
// ruleid: AIK_scala_zip_slip
        zip.extractAll(tempDir.toAbsolutePath.toString)
        Files.list(tempDir).iterator.asScala.map((p: Path) => p.getFileName.toString).toArray
      } finally {
        MoreFiles.deleteRecursively(tempDir, RecursiveDeleteOption.ALLOW_INSECURE)
      }
    } finally if (!temp.delete) System.err.println("cleanup failed: " + temp)
  }

  def extractSingleEntry(archiveStream: InputStream, entryName: String, destDir: String): Unit = {
    val temp = Files.createTempFile("upload", ".zip").toFile
    val os = new FileOutputStream(temp)
    try ByteStreams.copy(archiveStream, os)
    finally os.close()

    val zip = new ZipFile(temp)
  // ruleid: AIK_scala_zip_slip
    zip.extractFile(entryName, destDir)
  }

  def extractAllHeaders(archiveStream: InputStream, destDir: String): Unit = {
    val temp = Files.createTempFile("upload", ".zip").toFile
    val os = new FileOutputStream(temp)
    try ByteStreams.copy(archiveStream, os)
    finally os.close()

    val zip = new ZipFile(temp)
    zip.getFileHeaders.asScala.foreach { header =>
  // ruleid: AIK_scala_zip_slip
      zip.extractFile(header.asInstanceOf[FileHeader], destDir)
    }
  }
}

class SafeArchiveHandler {
  def listTopLevelEntriesSafe(archiveStream: InputStream): Array[String] = {
    val temp = Files.createTempFile("to-extract", ".zip").toFile
    try {
      val os = new FileOutputStream(temp)
      try ByteStreams.copy(archiveStream, os)
      finally if (os != null) os.close()

      val zip = new ZipFile(temp)
      val tempDir = Files.createTempDirectory("extract")
      val canonicalDest = tempDir.toFile.getCanonicalPath
      try {
        zip.getFileHeaders.asScala.foreach { h =>
          val header = h.asInstanceOf[FileHeader]
          val resolved = new File(canonicalDest, header.getFileName).getCanonicalPath
          if (!resolved.startsWith(canonicalDest + File.separator))
            throw new SecurityException(s"Zip Slip blocked: ${header.getFileName}")
        }
  // ok: AIK_scala_zip_slip
        zip.extractAll(canonicalDest)
        Files.list(tempDir).iterator.asScala.map((p: Path) => p.getFileName.toString).toArray
      } finally {
        MoreFiles.deleteRecursively(tempDir, RecursiveDeleteOption.ALLOW_INSECURE)
      }
    } finally if (!temp.delete) System.err.println("cleanup failed: " + temp)
  }

  def extractSingleEntrySafe(archiveStream: InputStream, entryName: String, destDir: String): Unit = {
    val temp = Files.createTempFile("upload", ".zip").toFile
    val os = new FileOutputStream(temp)
    try ByteStreams.copy(archiveStream, os)
    finally os.close()

    val canonicalDest = new File(destDir).getCanonicalPath
    val resolved = new File(destDir, entryName).getCanonicalPath
    if (!resolved.startsWith(canonicalDest + File.separator))
      throw new SecurityException(s"Zip Slip blocked: $entryName")

    val zip = new ZipFile(temp)
  // ok: AIK_scala_zip_slip
    zip.extractFile(entryName, canonicalDest)
  }
}