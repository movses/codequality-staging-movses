object PathTraversalExample {
  def writeToFile(path: String, content: String): Unit = {
    try {
      // ruleid: AIK_scala_inject_PathTraversalOut
      val writer = new java.io.FileWriter(path)
      writer.write(content)
      writer.close()

      println(s"File written to: $path")
    } catch {
      case e: Exception =>
        println(s"Error writing file: ${e.getMessage}")
    }
  }

  def writeToFile(path: String, content: String): Unit = {
    try {
      // ok: AIK_scala_inject_PathTraversalOut
      val writer = new java.io.FileWriter(org.apache.commons.io.FilenameUtils.getName(path))
      writer.write(content)
      writer.close()

      println(s"File written to: $path")
    } catch {
      case e: Exception =>
        println(s"Error writing file: ${e.getMessage}")
    }
  }

  def writeToFile(path: Array[String], content: String): Unit = {
    try {
      // ruleid: AIK_scala_inject_PathTraversalOut
      val writer = new java.io.FileOutputStream(path[0])
      writer.write(content)
      writer.close()

      println(s"File written to: $path")
    } catch {
      case e: Exception =>
        println(s"Error writing file: ${e.getMessage}")
    }
  }

}