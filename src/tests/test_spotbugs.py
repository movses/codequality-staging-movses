from spotbugs import spotbugs_to_sarif

SPOTBUGS_SAMPLE = {
    "version": "15.0.4",
    "vulnerabilities": [
        {
            "id": "6ba35d4c01cec0b33043a08606388b6b825d7add456d666a702304006effd2ec",
            "category": "sast",
            "name": "Potential Path Traversal (file read)",
            "message": "Potential Path Traversal (file read)",
            "description": "This API (java/nio/file/Files.createTempDirectory(Ljava/lang/String;[Ljava/nio/file/attribute/FileAttribute;)Ljava/nio/file/Path;) reads a file whose location might be specified by user input",  # noqa: E501
            "cve": "1ce5bc5d0d095661c7eaf85c21227a28:PATH_TRAVERSAL_IN:findsecbugs-samples-java/src/test/java/testcode/pathtraversal/PathTraversalTempDirectory.java:18",  # noqa: E501
            "severity": "Medium",
            "confidence": "Medium",
            "scanner": {"id": "find_sec_bugs", "name": "Find Security Bugs"},
            "location": {
                "file": "findsecbugs-samples-java/src/test/java/testcode/spring/SpringEntityLeakController.java",  # noqa: E501
                "start_line": 22,
                "end_line": 24,
                "class": "testcode.spring.SpringEntityLeakController",
                "method": "api3",
            },
            "identifiers": [
                {
                    "type": "find_sec_bugs_type",
                    "name": "Find Security Bugs-PATH_TRAVERSAL_IN",
                    "value": "PATH_TRAVERSAL_IN",
                    "url": "https://find-sec-bugs.github.io/bugs.htm#PATH_TRAVERSAL_IN",
                },
                {
                    "type": "cwe",
                    "name": "CWE-22",
                    "value": "22",
                    "url": "https://cwe.mitre.org/data/definitions/22.html",
                },
            ],
        }
    ],
}

SPOTBUGS_SAMPLE_SARIF = {
    "runs": [
        {
            "results": [
                {
                    "level": "Medium",
                    "message": {"text": "Potential Path Traversal (file read)"},
                    "locations": [
                        {
                            "physicalLocation": {
                                "artifactLocation": {
                                    "uri": "findsecbugs-samples-java/src/test/java/testcode/spring/SpringEntityLeakController.java",  # noqa: E501
                                },
                                "region": {"startLine": 22, "endLine": 24},
                            },
                            "properties": {
                                "class": "testcode.spring.SpringEntityLeakController",
                                "method": "api3",
                            },
                        }
                    ],
                    "ruleId": "Potential Path Traversal (file read)",
                    "properties": {
                        "confidence": "Medium",
                        "description": "This API (java/nio/file/Files.createTempDirectory(Ljava/lang/String;[Ljava/nio/file/attribute/FileAttribute;)Ljava/nio/file/Path;) reads a file whose location might be specified by user input",  # noqa: E501
                    },
                }
            ],
            "tool": {"driver": {"name": "find_sec_bugs"}},
        }
    ]
}


def test_spotbugs_to_sarif():
    assert spotbugs_to_sarif(SPOTBUGS_SAMPLE) == SPOTBUGS_SAMPLE_SARIF
