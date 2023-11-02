const programmingLanguagesInfo = require('./language-extensions.json')

module.exports.getProgrammingLanguageNameByExtension = function(ext) {
    const programmingLanguageInfo = programmingLanguagesInfo.find(info => info.extensions.includes(ext))

    if (!programmingLanguageInfo) {
        return null
    }

    return programmingLanguageInfo.name
}