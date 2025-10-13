public with sharing class InsecureHttpRequest {

	public static void insecureRequestMethod() {
		HttpRequest req = new HttpRequest();
		// ruleid: AIK_Apex-insecure-http-requests
		req.setEndpoint('http://www.website.com');
	}

	public static void secureRequestMethod() {
		HttpRequest req = new HttpRequest();
		// ok: AIK_Apex-insecure-http-requests
		req.setEndpoint('https://www.website.com');
	}

	public static void httpRequestUsingLifeCycleCommunicatorConfigObject() {
		Communication_Provider__c insecureCommunicator = new Communication_Provider__c(
			Name = MY_COMMUNICATOR,
			// ruleid: AIK_Apex-insecure-http-requests
			Destination__c = 'http://www.website.com',
			Billable__c = true,
			IsActive__c = true,
			Class_Name__c = LifeCycleOAuth2Communicator.class.getName()
		);

		Communication_Provider__c secureCommunicator = new Communication_Provider__c(
			Name = MY_COMMUNICATOR,
			// ok: AIK_Apex-insecure-http-requests
			Destination__c = 'https://www.website.com',
			Billable__c = true,
			IsActive__c = true,
			Class_Name__c = LifeCycleOAuth2Communicator.class.getName()
		);
	}

    public static void createWebLink()
    {
        MetadataService.MetadataPort service = createService();
        MetadataService.WebLink webLink = new MetadataService.WebLink();
        webLink.fullName = 'unsafeLink';
        webLink.availability = 'online';
        webLink.displayType = 'link';
        webLink.encodingKey = 'UTF-8';
    // ruleid: AIK_Apex-insecure-http-requests
        webLink.url = 'http://www.foobar.com';
    }

    public static void createSafeWebLink()
    {
        MetadataService.MetadataPort service = createService();
        MetadataService.WebLink webLink = new MetadataService.WebLink();
        webLink.fullName = 'safeLink';
        webLink.availability = 'online';
        webLink.displayType = 'link';
        webLink.encodingKey = 'UTF-8';
    // ok: AIK_Apex-insecure-http-requests
        webLink.url = 'https://www.foobar.com';
    }

}