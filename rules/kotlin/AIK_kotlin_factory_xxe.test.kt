package parsers.DocumentBuilderFactory

import org.xml.sax.EntityResolver
import org.xml.sax.InputSource
import org.xml.sax.SAXException
import javax.xml.XMLConstants
import javax.xml.parsers.DocumentBuilder
import javax.xml.parsers.DocumentBuilderFactory
import javax.xml.parsers.ParserConfigurationException
import java.io.*

fun parseXmlUnsafe(input: File) {
    // ruleid: AIK_kotlin_factory_xxe
    val factory = DocumentBuilderFactory.newInstance()
    val builder = factory.newDocumentBuilder()
    val doc = builder.parse(input)  // Unsafe parsing
}

fun parseXmlSafe(input: File) {
    // ok: AIK_kotlin_factory_xxe
    val factory = DocumentBuilderFactory.newInstance().apply {
        // Disable DTDs completely - recommended approach
        setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
        
        // Alternative security configurations if DTDs must be enabled:
        setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
        setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "")
        setFeature("http://xml.org/sax/features/external-parameter-entities", false)
    }
    val builder = factory.newDocumentBuilder()
    val doc = builder.parse(input)  // Safe parsing
}

fun parseXmlSafe2(input: File) {
    // ok: AIK_kotlin_factory_xxe
    val factory = DocumentBuilderFactory.newInstance()
    
    // Disable DTDs completely - recommended approach
    factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
    
    // Additional security configurations if needed:
    factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
    factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "")
    factory.setFeature("http://xml.org/sax/features/external-parameter-entities", false)
    
    val builder = factory.newDocumentBuilder()
    val doc = builder.parse(input)  // Safe parsing
}

fun createNewParser(): XmlPullParser {
    // ruleid: AIK_kotlin_factory_xxe
        val xmlPullParserFactory = XmlPullParserFactory.newInstance()
        val xmlParser = xmlPullParserFactory.newPullParser()
        xmlParser.setFeature(XmlPullParser.FEATURE_PROCESS_NAMESPACES, false)
        return xmlParser
}

private fun parseXmlUnsafely(xmlText: String): org.w3c.dom.Document {
    // ruleid: AIK_kotlin_factory_xxe
    val factory = DocumentBuilderFactory.newInstance()
    // ruleid: AIK_kotlin_factory_xxe
    factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, false)
    // ruleid: AIK_kotlin_factory_xxe
    factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", false)
    // ruleid: AIK_kotlin_factory_xxe
    factory.setFeature("http://xml.org/sax/features/external-general-entities", true)
    // ruleid: AIK_kotlin_factory_xxe
    factory.setFeature("http://xml.org/sax/features/external-parameter-entities", true)
    // ruleid: AIK_kotlin_factory_xxe
    factory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", true)
    factory.isXIncludeAware = true
    factory.isExpandEntityReferences = true

    val builder = factory.newDocumentBuilder()
    return builder.parse(InputSource(StringReader(xmlText)))
}

class Foobar(input: File) {

    private var dbFactory: DocumentBuilderFactory

    init {
        //ruleid: AIK_kotlin_factory_xxe
        dbFactory = DocumentBuilderFactory.newInstance()
        val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
        dBuilder.parse(input)
    }

    fun doSmth(input: File) {
        //ruleid: AIK_kotlin_factory_xxe
        val dbFactory = DocumentBuilderFactory.newInstance()
        val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
        dBuilder.parse(input)
    }

    fun doSmthSecure(input: File) {
        //ok: AIK_kotlin_factory_xxe
        val dbFactory = DocumentBuilderFactory.newInstance()
        val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
        dbFactory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "")
        dBuilder.parse(input)
    }

    fun doSmthSecure2(input: File) {
        //ok: AIK_kotlin_factory_xxe
        val dbFactory = DocumentBuilderFactory.newInstance()
        val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
        dbFactory.setAttribute("http://javax.xml.XMLConstants/property/accessExternalDTD", "")
        dBuilder.parse(input)
    }

    //TODO:
    // `dbFactory` initiated in the constructor
    // and then used in `todoExample`
    constructor() : this(File("")) {
        //ruleid: AIK_kotlin_factory_xxe
        dbFactory = DocumentBuilderFactory.newInstance()
    }

    fun todoExample(input: File) {
        val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
        dBuilder.parse(input)
    }
}

class Tests {
    companion object {
        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testDefaultConfig() {
            println("Default Config")
            // ruleid: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testSetFeatureSecreProcessing() {
            println("setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)")
            // ok: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            dbFactory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testSetFeatureSecreProcessing2() {
            // ok: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            dbFactory.setFeature("http://javax.xml.XMLConstants/feature/secure-processing", true)
            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testAccessExternalDTD() {
            println("setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, \"\")")
            // ok: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            dbFactory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "")

            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testAccessExternalSchema() {
            println("setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, \"\")")
            // ruleid: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testDisallowDoctypeDecl() {
            println("setFeature(\"http://apache.org/xml/features/disallow-doctype-decl\", true)")
            // ok: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            dbFactory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
        @JvmStatic
        fun testExternalGeneralEntities() {
            println("setFeature(\"http://xml.org/sax/features/external-general-entities\", false)")
            // ruleid: AIK_kotlin_factory_xxe
            val dbFactory: DocumentBuilderFactory = DocumentBuilderFactory.newInstance()
            dbFactory.setFeature("http://xml.org/sax/features/external-general-entities", false)
            val dBuilder: DocumentBuilder = dbFactory.newDocumentBuilder()
            parseAll(dBuilder)
        }

        @Throws(ParserConfigurationException::class)
          fun testExternalParameterEntities() {
              println("setFeature(\"http://xml.org/sax/features/external-parameter-entities\", false)")
              // ok: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.setFeature("http://xml.org/sax/features/external-parameter-entities", false)
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testSetValidating() {
              println("setValidating(false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.isValidating = false
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testSetExpandEntities() {
              println("setExpandEntityReferences(false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.isExpandEntityReferences = false
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testSetXIncludeAware() {
              println("setXIncludeAware(false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.isXIncludeAware = false
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testXInclude() {
              println("setFeature(\"http://apache.org/xml/features/xinclude\", false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.setFeature("http://apache.org/xml/features/xinclude", false)
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testLoadExternalDTD() {
              println("setFeature(\"http://apache.org/xml/features/nonvalidating/load-external-dtd\", false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.setFeature("http://apache.org/xml/features/nonvalidating/load-external-dtd", false)
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testLoadDTDGrammar() {
              println("setFeature(\"http://apache.org/xml/features/nonvalidating/load-dtd-grammar\", false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.setFeature("http://apache.org/xml/features/nonvalidating/load-dtd-grammar", false)
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testNamespaces() {
              println("setFeature(\"http://apache.org/xml/features/namespaces\", false)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.setFeature("http://xml.org/sax/features/namespaces", false)
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testSetNameSpaceAware() {
              println("setNameSpaceAware(true)")
              // ruleid: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              dbFactory.isNamespaceAware = true
              val dBuilder = dbFactory.newDocumentBuilder()
              parseAll(dBuilder)
          }

          @Throws(ParserConfigurationException::class)
          fun testDocumentBuilder() {
              println("testDocumentBuilder set empty entity resolver")
              // ok: AIK_kotlin_factory_xxe
              val dbFactory = DocumentBuilderFactory.newInstance()
              val dBuilder = dbFactory.newDocumentBuilder()
              dBuilder.entityResolver = object : EntityResolver {
                  @Throws(SAXException::class, IOException::class)
                  override fun resolveEntity(publicId: String, systemId: String): InputSource {
                      return InputSource(StringReader(""))
                  }
              }
              parseAll(dBuilder)
          }
    }

    data class TransactionResponse(
        val code: Int = 0,
        val message: String = ""
    ) {
        companion object {
            const val COMMON_ERROR_CODE = 1009

            private fun fromXml(xml: String): void {
                // ok: AIK_kotlin_factory_xxe
                val factory = XmlPullParserFactory.newInstance().apply {
                    // Mitigate XML External Entity (XXE) attacks by disallowing DOCTYPE declarations.
                    setFeature(FEATURE_PROCESS_DOCDECL, false)
                    isNamespaceAware = true
                }

                val xpp = factory.newPullParser().apply {
                    setInput(StringReader(xml))
                }
                var isCode = false
                var isMessage = false
                var code = COMMON_ERROR_CODE
                var message = EMPTY_STRING

                return try {
                    var eventType = xpp.eventType
                    while (eventType != END_DOCUMENT) {
                        when (eventType) {
                            START_TAG if xpp.name == "ResponseCode" -> isCode = true
                            START_TAG if xpp.name == "ResponseMessage" -> isMessage = true
                            TEXT -> when {
                                isCode -> code = xpp.text.toIntOrNull() ?: COMMON_ERROR_CODE
                                isMessage -> message = xpp.text
                            }
                            END_TAG if xpp.name == "ResponseCode" -> isCode = false
                            END_TAG if xpp.name == "ResponseMessage" -> isMessage = false
                        }
                        eventType = xpp.next()
                    }

                    TransactionResponse(code, message)
                } catch (_: Exception) {
                    // ignored exception
                    TransactionResponse(code = COMMON_ERROR_CODE)
                }
            }
        }
    }

}
