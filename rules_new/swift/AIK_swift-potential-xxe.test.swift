import Foundation

let parser = XMLParser(data: xmlData)
// ruleid: AIK_swift-potential-xxe
parser.shouldResolveExternalEntities = true
parser.delegate = self
parser.parse()


let parser2 = XMLParser(data: xmlData)
// ok: AIK_swift-potential-xxe
parser2.shouldResolveExternalEntities = false
parser2.delegate = self
parser2.parse()

var parser3 = XMLParser(contentsOfURL: url)
parser3.delegate = self
// ruleid: AIK_swift-potential-xxe
parser3.shouldResolveExternalEntities = true
parser3.parse()


var parser4 = XMLParser(contentsOfURL: url)
parser4.delegate = self
// ok: AIK_swift-potential-xxe
parser4.parse()


var parser5 = XMLParser(contentsOfURL: url)
parser5.delegate = self
// ok: AIK_swift-potential-xxe
parser5.shouldResolveExternalEntities = false
parser5.parse()

var parser6 = XMLParser(contentsOfURL: url)
parser6.delegate = self
parser6.shouldResolveExternalEntities = false
// ruleid: AIK_swift-potential-xxe
parser6.shouldResolveExternalEntities = true
parser6.parse()
