import org.xmlpull.v1.XmlPullParser
import org.xmlpull.v1.XmlPullParser.END_DOCUMENT
import org.xmlpull.v1.XmlPullParser.END_TAG
import org.xmlpull.v1.XmlPullParser.FEATURE_PROCESS_DOCDECL
import org.xmlpull.v1.XmlPullParser.START_TAG
import org.xmlpull.v1.XmlPullParser.TEXT
import org.xmlpull.v1.XmlPullParserFactory
import java.io.StringReader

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
