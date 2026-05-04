import org.xmlpull.v1.XmlPullParser
import org.xmlpull.v1.XmlPullParser.END_DOCUMENT
import org.xmlpull.v1.XmlPullParser.END_TAG
import org.xmlpull.v1.XmlPullParser.FEATURE_PROCESS_DOCDECL
import org.xmlpull.v1.XmlPullParser.START_TAG
import org.xmlpull.v1.XmlPullParser.TEXT
import org.xmlpull.v1.XmlPullParserFactory
import java.io.StringReader

fun parseXmlUnsafeEmptyApply(input: File) {
    // the rule should match when apply doesn't protect against XXE:
    // ruleid: AIK_kotlin_factory_xxe
    val factory = DocumentBuilderFactory.newInstance().apply {
        isNamespaceAware = true
    }
    val builder = factory.newDocumentBuilder()
    val doc = builder.parse(input)  // Unsafe parsing
}