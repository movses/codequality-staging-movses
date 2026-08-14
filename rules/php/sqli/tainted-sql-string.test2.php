<?php

namespace Vendor\Module\Controller\Index;

use Magento\Framework\App\Action\Action;
use Magento\Framework\App\Action\Context;
use Magento\Framework\App\ResourceConnection;
use Magento\Framework\Controller\ResultFactory;

class Vulnerable extends Action
{
    /**
     * @var ResourceConnection
     */
    private $resourceConnection;

    public function __construct(
        Context $context,
        ResourceConnection $resourceConnection
    ) {
        parent::__construct($context);
        $this->resourceConnection = $resourceConnection;
    }

    function getUnpaidOrderCount(): int
    {
        $customerId = (int) $this->customerSession->getCustomerId();

        if ($customerId === 0) {
        return 0;
        }

        $connection = $this->resourceConnection->getConnection();
        $select = 'SELECT COUNT(*) FROM ' . $this->resourceConnection->getTableName('sales_order')
        . ' WHERE customer_id = ' . $customerId
        . ' AND total_due > ' . self::ZERO_TOLERANCE;

        $status = (string) $this->request->getParam('status', '');
        if ($status !== '') {
        //ruleid: AIK_tainted-sql-string
        $select .= " AND status = '" . $status . "'";
        }

        return (int) $connection->fetchOne($select);
    }

  public function execute()
  {
        $connection = $this->resourceConnection->getConnection();

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getParam('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getParams()['id'];

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getPost('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getPostValue('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getQuery('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getContent();

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getHeader('X-Product-Id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getCookie('product_id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->getRequest()->getServer('QUERY_STRING');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getParam('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getParams()['id'];

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getPost('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getPostValue('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getQuery('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getContent();

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getHeader('X-Product-Id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getCookie('product_id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM catalog_product_entity WHERE entity_id = " . $this->request->getServer('QUERY_STRING');

        $result = $connection->fetchRow($sql);

        /** @var \Magento\Framework\Controller\Result\Raw $response */
        $response = $this->resultFactory->create(ResultFactory::TYPE_RAW);
        $response->setContents(print_r($result, true));

        return $response;
    }

}

$queryBuilder = function ($languageCode) {
    //ruleid: AIK_tainted-sql-string
    return "SELECT '{$languageCode}' AS code";
};

echo $queryBuilder($_GET['languageCode'] ?? 'en');

use Yii;
use yii\web\Controller;

class ProductController extends Controller
{
    public function actionIndex()
    {
        $request = Yii::$app->request;

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . Yii::$app->request->get('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . Yii::$app->request->post('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . Yii::$app->request->getBodyParam('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . Yii::$app->request->getQueryParam('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . Yii::$app->request->getBodyParams()['id'];

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . Yii::$app->request->getQueryParams()['id'];

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE name = '" . Yii::$app->request->headers->get('X-Product-Name') . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE session_id = '" . Yii::$app->request->cookies->getValue('session_id') . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM requests WHERE user_agent = '" . Yii::$app->request->userAgent . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM requests WHERE referrer = '" . Yii::$app->request->referrer . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM logs WHERE body = '" . Yii::$app->request->rawBody . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . $request->get('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . $request->post('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . $request->getBodyParam('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . $request->getQueryParam('id');

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . $request->getBodyParams()['id'];

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE id = " . $request->getQueryParams()['id'];

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE name = '" . $request->headers->get('X-Product-Name') . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM product WHERE session_id = '" . $request->cookies->getValue('session_id') . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM requests WHERE user_agent = '" . $request->userAgent . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM requests WHERE referrer = '" . $request->referrer . "'";

        //ruleid: AIK_tainted-sql-string
        $sql = "SELECT * FROM logs WHERE body = '" . $request->rawBody . "'";
    }
}