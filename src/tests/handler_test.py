
BRAKEMAN_SAMPLE = {
          "ruleId": "BRAKE0029",
          "ruleIndex": 11,
          "level": "error",
          "message": {
            "text": "Session secret should not be included in version control."
          },
          "locations": [
            {
              "physicalLocation": {
                "artifactLocation": {
                  "uri": "config/initializers/secret_token.rb",
                  "uriBaseId": "%SRCROOT%"
                },
                "region": {
                  "startLine": 12
                }
              }
            }
          ]
        },

          "locations": [
            {
              "physicalLocation": {
                "artifactLocation": {
                  "uri": "js/controllers/help.js",
                  "uriBaseId": "%SRCROOT%"
                },
                "region": {
                  "endColumn": 70,
                  "endLine": 23,
                  "snippet": {
                    "text": "\t\t$('page').innerHTML = template.render({ handleiding: handleiding});"
                  },
                  "startColumn": 3,
                  "startLine": 23
                }
              }
            }
          ],