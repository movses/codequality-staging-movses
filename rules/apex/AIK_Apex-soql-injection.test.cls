/*
 * Test controller utilizing unescaped URL params
 */
public class ApexSOQLInjectionFromUnescapedURLParam {

	public void test1() {
		String unescapedString = ApexPage.getCurrentPage().getParameters.get('url_param');
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + unescapedString);
	}

	public void test2() {
		String unescapedString = RestContext.Request.requestBody.toString();
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + unescapedString);
	}

	public void test3() {
		String unescapedString = RestContext.request.requestURI;
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + unescapedString);
	}

	public void test4() {
		String unescapedString = ApexPage.getCurrentPage().getUrl();
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + unescapedString);
	}

	public void test5() {
		String unescapedString = ApexPage.getCurrentPage().getParameters.get('url_param');
		String someQueryClause = someOtherString + unescapedString;
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + someQueryClause);
	}

    public String name { get; set; } 

    public PageReference query() {
        String qryString = 'SELECT Id FROM Contact WHERE ' +
    		// ruleid: AIK_Apex-soql-injection
            '(IsDeleted = false and Name like \'%' + name + '%\')';
        List<Contact> queryResult = Database.query(qryString);
        System.debug('query result is ' + queryResult);
        return null;
    }

    public PageReference query2() {
        // ok: AIK_Apex-soql-injection
        String qryString = 'SELECT Id FROM Contact WHERE (IsDeleted = false and Name like % :name %)';
        List<Contact> queryResult = Database.query(qryString);
        System.debug('query result is ' + queryResult);
        return null;
    }

    public PageReference querySafe() { 
        String queryName = '%' + name + '%';
        List<Contact> queryResult = [SELECT Id FROM Contact WHERE
        // ok: AIK_Apex-soql-injection 
           (IsDeleted = false and Name like :queryName)];
        System.debug('query result is ' + queryResult);
        return null; 
    } 

	public void test6() {
		String unescapedString = ApexPage.getCurrentPage().getParameters.get('url_param');
		String escapedString = String.escapeSingleQuotes(unescapedString);
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + escapedString);
	}

	public void test7() {
		String unescapedString = ApexPage.getCurrentPage().getParameters.get('url_param');
		String escapedString = String.escapeSingleQuotes(unescapedString);
		String someQueryClause = someOtherString + escapedString;
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + someQueryClause);
	}

	public void test8() {
		String unescapedString = ApexPage.getCurrentPage().getParameters.get('url_param');
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + String.escapeSingleQuotes(unescapedString));
	}

    @HttpGet
    global static list<Contact> getContactList() {
        String strAccId = '';
        String strLeadSource = '';
        list<Contact> lstCons;
        RestRequest restReq = RestContext.request;
        RestResponse restRes = RestContext.response;
        // Reading parametrs from URL
        strAccId = restReq.params.get('accountId');
        strLeadSource = restReq.params.get('leadSource');
        if(!String.isBlank(strAccId) && !String.isBlank(strLeadSource)) {
		    // ok: AIK_Apex-soql-injection
            lstCons = [Select Id, Name, Email FROM Contact WHERE AccountId =:strAccId AND LeadSource =: strLeadSource];
        }
        return lstCons;
    }

    @HttpGet
    global static Account doGet() {
        RestRequest req = RestContext.request;
        RestResponse res = RestContext.response;
        String accountId = req.requestURI.substring(req.requestURI.lastIndexOf('/')+1);
		// ok: AIK_Apex-soql-injection
        Account result = [SELECT Id, Name, Phone, Website FROM Account WHERE Id = :accountId];
        return result;
    }

    @AuraEnabled(Cacheable=true scope='global')
    public static PagedResult getProducts(Filters filters, Integer pageNumber) {
        String key, whereClause = '';
        Decimal maxPrice;
        String[] categories, materials, levels, criteria = new List<String>{};
        if (filters != null) {
            maxPrice = filters.maxPrice;
            materials = filters.materials;
            levels = filters.levels;
            if (!String.isEmpty(filters.searchKey)) {
                key = '%' + filters.searchKey + '%';
                criteria.add('Name LIKE :key');
            }
            if (filters.maxPrice >= 0) {
                maxPrice = filters.maxPrice;
                criteria.add('MSRP__c <= :maxPrice');
            }
            if (filters.categories != null) {
                categories = filters.categories;
                criteria.add('Category__c IN :categories');
            }
            if (filters.levels != null) {
                levels = filters.levels;
                criteria.add('Level__c IN :levels');
            }
            if (filters.materials != null) {
                materials = filters.materials;
                criteria.add('Material__c IN :materials');
            }
            if (criteria.size() > 0) {
                whereClause = 'WHERE ' + String.join(criteria, ' AND ');
            }
        }
        Integer pageSize = ProductController.PAGE_SIZE;
        Integer offset = (pageNumber - 1) * pageSize;
        PagedResult result = new PagedResult();
        result.pageSize = pageSize;
        result.pageNumber = pageNumber;
        result.totalItemCount = Database.countQuery(
            // ok: AIK_Apex-soql-injection
            'SELECT count() FROM Product__c ' + whereClause
        );
        result.records = Database.query(
            'SELECT Id, Name, MSRP__c, Description__c, Category__c, Level__c, Picture_URL__c, Material__c FROM Product__c ' +
                // ok: AIK_Apex-soql-injection
                whereClause +
                ' WITH USER_MODE' +
                ' ORDER BY Name LIMIT :pageSize OFFSET :offset'
        );
        return result;
    }

    public static List<Account> getAccount(String searchValue) {
    String likeValue = '%' + searchValue + '%';
    return (List<Account>) Database.query(
        // ok: AIK_Apex-soql-injection
        'SELECT Name FROM Account WHERE Name LIKE :likeValue'
    );
  }

    public void test9(String t1) {
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + t1);
	}

	public void test10(String t1) {
		String t2 = t1;
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + t2);
	}

	public void test11(String t1) {
		String escapedStr = String.escapeSingleQuotes(t1);
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + escapedStr);
	}

	public void test12(String t1) {
		String t2 = t1;
		String escapedStr = String.escapeSingleQuotes(t2);
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + escapedStr);
	}

	public void test13(Integer t0, String t1, Integer t2) {
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + t1);
	}

	public void test14(Integer t0, String t1, Integer t2) {
		String t2 = t1;
		// ruleid: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + t2);
	}

	public void test15(Integer t0, String t1, Integer t2) {
		String escapedStr = String.escapeSingleQuotes(t1);
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + escapedStr);
	}

	public void test16(Integer t0, String t1, Integer t2) {
		String t2 = t1;
		String escapedStr = String.escapeSingleQuotes(t2);
		// ok: AIK_Apex-soql-injection
		Database.query('SELECT Id FROM Account' + escapedStr);
	}

	@AuraEnabled(Cacheable=true)
	public static List<SomeObject> findObjects(String objectName, String searchKey) {
		List<SObject> results = Database.query(
			'SELECT Id, Name ' +
		        // ruleid: AIK_Apex-soql-injection
				'FROM ' + objectName + ' ' +
		        // ok: AIK_Apex-soql-injection
				'WHERE Name LIKE \'%' + String.escapeSingleQuotes(searchKey) + '%\' ' +
				'WITH SECURITY_ENFORCED ' +
				'LIMIT 25'
		);

		return results;
	}
    
    @AuraEnabled(Cacheable=true scope='global')
    public static List<String> getRecordInfo(String productOrFamilyName) {
        List<String> recordInfo = new List<String>();

        // ok: AIK_Apex-soql-injection
        List<Product__c> cProductList = [
            SELECT ID
            FROM Product__c
            WHERE NAME = :productOrFamilyName
            WITH USER_MODE
        ];
        if (cProductList.size() > 0) {
            recordInfo.add(cProductList[0].ID);
            recordInfo.add('Product__c');
            return recordInfo;
        }

        // ok: AIK_Apex-soql-injection
        List<Product_Family__c> cProductFamilyList = [
            SELECT ID
            FROM Product_Family__c
            WHERE NAME = :productOrFamilyName
            WITH USER_MODE
        ];
        if (cProductFamilyList.size() > 0) {
            recordInfo.add(cProductFamilyList[0].ID);
            recordInfo.add('Product_Family__c');
            return recordInfo;
        }
        return null;
    }

    public List<Contact> searchContacts(String searchTerm) {
        String query = String.format('SELECT Id, Name, Email FROM Contact WHERE Name LIKE \'%{0}%\'',
            // ruleid: AIK_Apex-soql-injection
            new List<String>{ searchTerm });
        return Database.query(query);
    }

    public List<Contact> searchContacts(String searchTerm, String searchTerm2) {
        String query = 'SELECT Id, Name, Email FROM Contact WHERE Name LIKE ';
        // ruleid: AIK_Apex-soql-injection
        String.join(query, searchTerm);
        return Database.query(query);
    }

    public List<Contact> searchContacts(String searchTerm, String searchTerm2, String searchTerm3) {
        String query = 'SELECT Id, Name, Email FROM Contact WHERE Name LIKE ';
        // ruleid: AIK_Apex-soql-injection
        query += searchTerm;
        return Database.query(query);
    }

    public List<Account> getAccountsByIndustry(String industryInput) {
        StringBuilder queryBuilder = new StringBuilder();
        queryBuilder.append('SELECT Id, Name, Industry ');
        queryBuilder.append('FROM Account ');
        // ruleid: AIK_Apex-soql-injection
        queryBuilder.append(industryInput);
        queryBuilder.append('WHERE Industry = \'')
            // ruleid: AIK_Apex-soql-injection
            .append(industryInput)
            .append('\'');

        return Database.query(queryBuilder.toString());
    }
}
