<apex:page controller="XSSDemoController" showHeader="true" sidebar="true">
    <apex:sectionHeader title="XSS Vulnerabilities Demo" subtitle="Educational Purpose Only"/>

 <apex:page controller="XSSDemoController" showHeader="true" sidebar="true">
    <apex:sectionHeader title="XSS Vulnerabilities Demo" subtitle="Educational Purpose Only"/>
    
    <apex:form id="theForm">
        <apex:pageBlock title="XSS Test Area" mode="edit">
            <apex:pageBlockSection title="User Input Section" columns="1">
                <!-- User input that will be used in various vulnerable contexts -->
                <apex:inputText value="{!userInput}" label="Enter some text" style="width: 300px;"/>
                <apex:inputTextarea value="{!userTextArea}" label="Enter description" rows="3" style="width: 300px;"/>
                <apex:commandButton value="Submit" action="{!processInput}" rerender="outputSection"/>
            </apex:pageBlockSection>
        </apex:pageBlock>
        
        <apex:pageBlock title="XSS Vulnerable Patterns" id="outputSection">
            <apex:pageBlockSection title="⚠️ VULNERABLE EXAMPLES" columns="1">
                
                <!-- VULNERABLE: outputText with escape=false -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Vulnerable outputText (escape=false)"/>
// ruleid: AIK_Apex_insecure-page-patterns
                    <apex:outputText value="{!userInput}" escape="false"/>
                </apex:pageBlockSectionItem>
                
                <!-- VULNERABLE: Direct merge field in HTML -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Vulnerable direct merge in HTML"/>
// ruleid: AIK_Apex_insecure-page-patterns
                    <h1>{!userInput}</h1>
                </apex:pageBlockSectionItem>
                
                <!-- VULNERABLE: Unencoded URL parameter in JavaScript -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Vulnerable JavaScript with URL param"/>
// ruleid: AIK_Apex_insecure-page-patterns
                    <script>
                        var retURL = "{!$CurrentPage.parameters.retURL}";
                    </script>
                </apex:pageBlockSectionItem>
                
                <!-- VULNERABLE: document.write with user data -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Vulnerable document.write"/>
                    <script>
// ruleid: AIK_Apex_insecure-page-patterns
                        document.write('User data: {!userInput}');
                    </script>
                </apex:pageBlockSectionItem>
                
            </apex:pageBlockSection>
            
            <apex:pageBlockSection title="✅ SECURE ALTERNATIVES" columns="1">
                
                <!-- SECURE: outputText with default escape=true -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Secure outputText (default escape=true)"/>
// ok: AIK_Apex_insecure-page-patterns
                    <apex:outputText value="{!userInput}"/>
                </apex:pageBlockSectionItem>
                
                <!-- SECURE: HTMLENCODE for direct HTML -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Secure HTMLENCODE in HTML"/>
// ok: AIK_Apex_insecure-page-patterns
                    <h1><apex:outputText value="{!HTMLENCODE(userInput)}"/></h1>
                </apex:pageBlockSectionItem>
                
                <!-- SECURE: JSENCODE for JavaScript -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Secure JavaScript with JSENCODE"/>
                    <script>
// ok: AIK_Apex_insecure-page-patterns
                        var secureRetURL = "{!JSENCODE($CurrentPage.parameters.retURL)}";
                    </script>
                </apex:pageBlockSectionItem>
                
                <!-- SECURE: Avoid document.write, use proper DOM methods -->
                <apex:pageBlockSectionItem>
                    <apex:outputLabel value="Secure DOM manipulation"/>
                    <div id="secureOutput"></div>
// ok: AIK_Apex_insecure-page-patterns
                    <script>
                        var secureData = "{!JSENCODE(userInput)}";
                    </script>
                </apex:pageBlockSectionItem>
    
                
            </apex:pageBlockSection>
            
            <apex:pageBlockSection title="🔍 XSS PAYLOAD EXAMPLES" columns="1">
                <apex:pageBlockTable value="{!xssExamples}" var="example">
                    <apex:column headerText="Payload">
                        <apex:outputText value="{!example.payload}"/>
                    </apex:column>
                    <apex:column headerText="Description">
                        <apex:outputText value="{!example.description}"/>
                    </apex:column>
                    <apex:column headerText="Risk Level">
                        <apex:outputText value="{!example.riskLevel}" style="{!IF(example.riskLevel=='High','color:red','color:orange')}"/>
                    </apex:column>
                </apex:pageBlockTable>
            </apex:pageBlockSection>
        </apex:pageBlock>
    </apex:form>
 

<script type="text/javascript">
    var jobInterval;
    Visualforce.remoting.timeout = 120000; // Set timeout at page level


    function getJobStatusInt(jobId) {
        // This remoting call will use the page's timeout value
        Visualforce.remoting.Manager.invokeAction(
            '{!$RemoteAction.PickleScenarios.getTestStatus}',
            jobId,
            handleResult
        );
    }

    function handleResult(result, event) {
        var elt = document.getElementById('status');
        elt.innerHTML = result.replace('&lt;', '<').replace('&gt;', '>');
        if (result.indexOf('Completed') >= 0) {
            clearInterval(jobInterval);
            refresh();
        }
        return false;
    }
    
    function toggle(eltId) {
        var elt = document.getElementById(eltId);
        if (elt.style.display == 'none') elt.style.display = '';
        else elt.style.display = 'none';
        return false;
    }
</script>

<apex:form >

<apex:pageBlock title="Pickle Repository" id="titleBlock">

<script type="text/javascript">
    function getJobStatus() { getJobStatusInt('{!testJobId}'); }

    if ('{!testJobId}' != '') jobInterval = setInterval(getJobStatus, 1000);
</script>

    <apex:selectList value="{!componentIdx}" size="1">
        <apex:selectOptions value="{!listComponents}"/>
    </apex:selectList>

    <apex:commandButton value="Refresh" action="{!refresh}"/>

    <div id="status"></div>

</apex:pageBlock>

<apex:actionFunction name="refresh" action="{!checkTestStatus}"/>

<apex:pageBlock title="Aliases" id="aliasBlock">
    <apex:repeat value="{!aliases}" var="a">
        <b>{!a.nb + 1}) <a href="javaScript:toggle('alias{!a.nb}');">{!a.pattern}</a></b>
        <div id="alias{!a.nb}" style="{!IF (a.hasError, '',
// ruleid: AIK_Apex_insecure-page-patterns
        'display:none;')}"><pre><apex:outputText escape="false" value="{!a.expandsToHTML}"/></pre></div>
    </apex:repeat>
</apex:pageBlock>

<apex:pageBlock id="hiddenBlock" rendered="false"></apex:pageBlock>
// ruleid: AIK_Apex_insecure-page-patterns
<script>var data = '{!userInput}';</script>
// ruleid: AIK_Apex_insecure-page-patterns
<div>{!userInput}</div>
</apex:form>
<script> 
    var x = "";
// ruleid: AIK_Apex_insecure-page-patterns
    x.innerHTML = '{!$CurrentPage.parameters.userparam}'; 
</script>
<script> 
    var x = "";
// ruleid: AIK_Apex_insecure-page-patterns
    x.outerHTML = '{!$CurrentPage.parameters.userparam}'; 
</script>
// ruleid: AIK_Apex_insecure-page-patterns
<script> document.write('{!renderParam}'); </script>
// ruleid: AIK_Apex_insecure-page-patterns
<script> var foo = '{!userParam}'; </script>
// ok: AIK_Apex_insecure-page-patterns
<script> var foo = '{!HTMLENCODE($CurrentPage.parameters.userparam})'; </script>
// ruleid: AIK_Apex_insecure-page-patterns
<apex:includeScript value="{!$CurrentPage.parameters.userInput}" />
</apex:page>
