const path = require('path')
const programmingLanguagesInfo = require('./language-extensions.json')

module.exports.getProgrammingLanguageUsageMap = function(files) {

    const programmingLanguageUsageMap = {}

    for (const fileName of files) {
        const { ext } = path.parse(fileName);

        if (!ext) {
            continue
        }

        const programLanguageName = getProgrammingLanguageNameByExtension(ext)
        
        if (!programLanguageName) {
            continue
        }

        programmingLanguageUsageMap[programLanguageName] = programmingLanguageUsageMap[programLanguageName] || 0
        ++programmingLanguageUsageMap[programLanguageName]
    }

    return programmingLanguageUsageMap
}

function getProgrammingLanguageNameByExtension(ext) {
    const programmingLanguageInfo = programmingLanguagesInfo.find(info => info.extensions.includes(ext))

    if (!programmingLanguageInfo) {
        return null
    }

    return programmingLanguageInfo.name
}