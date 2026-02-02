const path = require('path')
const programmingLanguagesInfo = require('./language-extensions.json')

module.exports.getProgrammingLanguageUsageMap = function(files) {

    const programmingLanguageUsageMap = {}

    for (const fileName of files) {
        const { ext, base } = path.parse(fileName);

        const programLanguageName = getProgrammingLanguageNameByExtensionOrFileName(ext, base)
        
        if (!programLanguageName) {
            continue
        }

        programmingLanguageUsageMap[programLanguageName] = programmingLanguageUsageMap[programLanguageName] || 0
        ++programmingLanguageUsageMap[programLanguageName]
    }

    return programmingLanguageUsageMap
}

function getProgrammingLanguageNameByExtensionOrFileName(ext, baseFileName) {
    const programmingLanguageInfo = programmingLanguagesInfo.find(info => {
        const hasMatchingExtensions = info.extensions.includes(ext)
        if (hasMatchingExtensions) {
            return true
        }

        if (info.filenames) {
            const hasMatchingFileNames = info.filenames.includes(baseFileName)
            if (hasMatchingFileNames) {
                return true
            }
        }

        return false
    })

    if (!programmingLanguageInfo) {
        return null
    }

    return programmingLanguageInfo.name
}