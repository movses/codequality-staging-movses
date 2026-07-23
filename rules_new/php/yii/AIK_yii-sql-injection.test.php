<?php

namespace app\controllers;

use Yii;
use yii\web\Controller;
use yii\db\Query;
use yii\db\Expression;
use app\models\FileData;
use app\models\Selection;
use app\models\User;

class CustomQueryBuilder
{
    public static function build(string $sql, int $customer_id, array $post_data)
    {
        // todoruleid: AIK_yii-sql-injection
        return FileData::find()->where('fk_customer = ' . $customer_id . ' AND (' . $sql . ')');
    }
}

class DataController extends Controller
{
    public function actionRefreshselectietable()
    {
        $request = Yii::$app->request;
        $post_query = $request->post('query');
        $query = $post_query['sql'] ?? '';
        $customer_id = 1;

        // ruleid: AIK_yii-sql-injection
        FileData::find()->where('fk_customer = ' . $customer_id . ' AND (' . $query . ')');

        CustomQueryBuilder::build($query, $customer_id, $request->post());

        $this->build($query, $customer_id, $request->post());
    }

    public function build(string $sql, int $customer_id, array $post_data)
    {
        // ruleid: AIK_yii-sql-injection
        return FileData::find()->where('fk_customer = ' . $customer_id . ' AND (' . $sql . ')');
    }

    public function actionSearch($q)
    {
        // ruleid: AIK_yii-sql-injection
        $a = User::find()->where('name = ' . $q)->all();

        // ruleid: AIK_yii-sql-injection
        $b = User::find()->where('name = "' . $q . '"')->all();

        // ok: AIK_yii-sql-injection
        $c = User::find()->where(['name' => $q])->all();

        // ok: AIK_yii-sql-injection
        $d = User::find()->where('name = :name', [':name' => $q])->all();
    }

    public function actionRaw()
    {
        $request = Yii::$app->request;
        $sql = $request->post('sql');

        // ruleid: AIK_yii-sql-injection
        $c = (new Query())->select(new Expression($sql))->from('user')->all();

    }

    public function actionSuperglobals()
    {
        // ruleid: AIK_yii-sql-injection
        User::find()->where('email = "' . $_GET['email'] . '"')->one();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('email = "' . $_POST['email'] . '"')->one();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('email = "' . $_REQUEST['email'] . '"')->one();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('email = "' . $_COOKIE['email'] . '"')->one();
    }

    public function actionQueryBuilderApis($tainted)
    {
        $query = User::find();

        // ruleid: AIK_yii-sql-injection
        $query->andWhere('status = ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->orWhere('status = ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->having('COUNT(*) > ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->andHaving('COUNT(*) > ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->orHaving('COUNT(*) > ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->orderBy($tainted);
        // ruleid: AIK_yii-sql-injection
        $query->groupBy($tainted);
        // ruleid: AIK_yii-sql-injection
        $query->select($tainted);
        // ruleid: AIK_yii-sql-injection
        $query->addSelect($tainted);
        // ruleid: AIK_yii-sql-injection
        $query->from($tainted);
        // ruleid: AIK_yii-sql-injection
        $query->leftJoin('profile', 'profile.user_id = user.id AND profile.type = ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->innerJoin('profile', 'profile.user_id = user.id AND profile.type = ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->rightJoin('profile', 'profile.user_id = user.id AND profile.type = ' . $tainted);
        // ruleid: AIK_yii-sql-injection
        $query->join('LEFT JOIN', 'profile', 'profile.user_id = user.id AND profile.type = ' . $tainted);

        // ok: AIK_yii-sql-injection
        $query->andWhere(['status' => $tainted]);
        // ok: AIK_yii-sql-injection
        $query->orWhere(['status' => $tainted]);
        // ok: AIK_yii-sql-injection
        $query->orderBy(['name' => SORT_ASC]);
        // ok: AIK_yii-sql-injection
        $query->select(['id', 'name']);

        $id = (int) $tainted;
        // ok: AIK_yii-sql-injection
        $query->where('id = ' . $id);
        // ok: AIK_yii-sql-injection
        $query->where('id = ' . intval($tainted));

        $quoted = Yii::$app->db->quoteValue($tainted);
        // ok: AIK_yii-sql-injection
        $query->where('name = ' . $quoted);
    }

    public function actionYiiAppRequest()
    {
        // ruleid: AIK_yii-sql-injection
        User::find()->where('id = ' . Yii::$app->request->get('id'))->one();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('id = ' . Yii::$app->request->post('id'))->one();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('id = ' . Yii::$app->request->getQueryParam('id'))->one();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('id = ' . Yii::$app->request->getBodyParam('id'))->one();
    }

    public function actionFilterWhere($tainted)
    {
        // ruleid: AIK_yii-sql-injection
        User::find()->filterWhere('name = ' . $tainted)->all();
        // ruleid: AIK_yii-sql-injection
        User::find()->andFilterWhere('name = ' . $tainted)->all();
        // ruleid: AIK_yii-sql-injection
        User::find()->orFilterWhere('name = ' . $tainted)->all();

        // ok: AIK_yii-sql-injection
        User::find()->filterWhere(['name' => $tainted])->all();
    }
}

class ExtraCoverageController extends Controller
{
    public function actionMoreSources()
    {
        global $argv;
        // ruleid: AIK_yii-sql-injection
        User::find()->where('id = ' . $argv[1])->one();

        $request = Yii::$app->request;
        $bodyParams = $request->getBodyParams();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('name = ' . $bodyParams['name'])->one();

        $queryParams = Yii::$app->request->getQueryParams();
        // ruleid: AIK_yii-sql-injection
        User::find()->where('name = ' . $queryParams['name'])->one();
    }


    public function actionMoreSanitizers($tainted)
    {
        // ok: AIK_yii-sql-injection
        User::find()->where('id = ' . floatval($tainted))->one();

        // ok: AIK_yii-sql-injection
        User::find()->where('id = ' . (float)$tainted)->one();

        // ok: AIK_yii-sql-injection
        User::find()->where('is_active = ' . (bool)$tainted)->one();

        $safeInt = (int)$tainted;
        // ok: AIK_yii-sql-injection
        User::find()->where('id = ' . $safeInt)->one();

        $safeFloat = (float)$tainted;
        // ok: AIK_yii-sql-injection
        User::find()->where('id = ' . $safeFloat)->one();

        $safeBool = (bool)$tainted;
        // ok: AIK_yii-sql-injection
        User::find()->where('is_active = ' . $safeBool)->one();
    }
}


class CustomModel extends \yii\base\Model
{
    private function doPrivateSearch($taintedQuery)
    {
        // ruleid: AIK_yii-sql-injection
        return (new Query())->select(new Expression($taintedQuery))->from('data')->all();
    }
    
    public function run() {
        $this->doPrivateSearch(Yii::$app->request->get('q'));
    }
}

class SafeHelper
{
    public static function byId(string $id)
    {
        // ok: AIK_yii-sql-injection
        return User::find()->where(['id' => $id])->one();
    }
}

class TrueIntrafileTestController extends Controller
{
    private function fetchDangerousInput()
    {
        return Yii::$app->request->post('hidden_payload');
    }

    public function actionTestReturnTracking()
    {
        $data = $this->fetchDangerousInput();

        // ruleid: AIK_yii-sql-injection
        User::find()->where('username = ' . $data)->all();
    }

    public function actionTestClosureTracking()
    {
        $getTaint = function() {
            return $_GET['q'];
        };

        $closureData = $getTaint();

        // ruleid: AIK_yii-sql-injection
        User::find()->where('email = "' . $closureData . '"')->one();
    }
    
    public function actionTestPropertyTracking()
    {
        $this->taintedProperty = Yii::$app->request->getBodyParam('id');
        $this->executePropertySink();
    }

    private function executePropertySink()
    {
        // ruleid: AIK_yii-sql-injection
        User::find()->andWhere('id = ' . $this->taintedProperty)->all();
    }

    public function authenticate(Request $request, Route $route)
    {
        $this->validateAuthorizationHeader($request);
        // ok: AIK_yii-sql-injection
        $credentials = Str::from($request->header('authorization'))->afterFirst('Basic')->trim();
        // ok: AIK_yii-sql-injection
        $credentials = Str::from(base64_decode($credentials))->split(':'); 
    }
}

class EdgeCaseController extends \yii\web\Controller
{
    public function actionBulk()
    {
        $status = Yii::$app->request->post('status');

        // ruleid: AIK_yii-sql-injection        
        User::updateAll(['is_active' => 0], "status = " . $status);
        // ruleid: AIK_yii-sql-injection 
        User::deleteAll("status = '" . $status . "'");
    }
}

class RelationController extends \yii\web\Controller
{
    public function actionFilter()
    {
        $role = Yii::$app->request->get('role_name');

        return User::find()
            ->joinWith('permissions')
            // ruleid: AIK_yii-sql-injection 
            ->onCondition("permissions.role = '" . $role . "'")
            ->all();
    }
}

class TrackingController extends \yii\web\Controller
{
    public function actionTrack()
    {
        $request = Yii::$app->request;
        
        $userAgent = $request->headers->get('User-Agent');
        $cookieToken = $request->cookies->getValue('session_tracker');

        $query = (new \yii\db\Query())
            ->from('tracking')
            // ruleid: AIK_yii-sql-injection 
            ->where("agent = '" . $userAgent . "' AND token = '" . $cookieToken . "'");
    }
}


class CommandController extends Controller
{
    public function actionCleanup()
    {
        $status = Yii::$app->request->post('status');

        
        Yii::$app->db->createCommand()
            // ruleid: AIK_yii-sql-injection 
            ->update('users', ['active' => 0], "status = " . $status)
            ->execute();

        Yii::$app->db->createCommand()
            // ruleid: AIK_yii-sql-injection 
            ->delete('users', "status = '" . $status . "'")
            ->execute();
    }
}

class StatsController extends Controller
{
    public function actionReport()
    {
        $multiplier = Yii::$app->request->get('multiplier');

        // ruleid: AIK_yii-sql-injection 
        $total = User::find()->sum("balance * " . $multiplier);
        // ruleid: AIK_yii-sql-injection 
        $highest = (new \yii\db\Query())->from('orders')->max("amount + " . $multiplier);
    }
}

class SanitizerTestController extends Controller
{
    public function actionTestQuoters()
    {
        $request = Yii::$app->request;
        
        $unsafe_col = $request->get('sort_column');
        $safe_col = Yii::$app->db->quoteColumnName($unsafe_col);
        
        // ok: AIK_yii-sql-injection
        User::find()->select($safe_col)->all();

        $unsafe_table = $request->post('table_name');
        $safe_table = Yii::$app->db->quoteTableName($unsafe_table);
        
        // ok: AIK_yii-sql-injection
        Yii::$app->db->createCommand("SELECT * FROM " . $safe_table)->queryAll();
    }

    public function actionTestHashes()
    {
        $email = Yii::$app->request->post('email');
        $password = Yii::$app->request->post('password');

        $md5_hash = md5($email);
        $sha1_hash = sha1($email);
        $custom_hash = hash('sha256', $email);

        // ok: AIK_yii-sql-injection
        User::find()->where("email_hash = '" . $md5_hash . "'")->one();
        
        // ok: AIK_yii-sql-injection
        User::deleteAll("old_hash = '" . $sha1_hash . "'");

        // ok: AIK_yii-sql-injection
        User::find()->andWhere("secure_hash = '" . $custom_hash . "'")->all();

        $yii_hash = Yii::$app->security->generatePasswordHash($password);
        
        // ok: AIK_yii-sql-injection
        Yii::$app->db->createCommand()->delete('users', "password_hash = '" . $yii_hash . "'")->execute();
    }

    public function actionTestFiltersAndPdo()
    {
        $raw_input = Yii::$app->request->get('amount');
        $raw_id = Yii::$app->request->get('user_id');

        $safe_amount = filter_var($raw_input, FILTER_SANITIZE_NUMBER_FLOAT);
        $safe_id = filter_var($raw_id, FILTER_SANITIZE_NUMBER_INT);

        // ok: AIK_yii-sql-injection
        User::find()->where("balance > " . $safe_amount)->all();

        // ok: AIK_yii-sql-injection
        User::updateAll(['status' => 1], "id = " . $safe_id);

        $pdo_quote = Yii::$app->db->masterPdo->quote($raw_input);

        // ok: AIK_yii-sql-injection
        Yii::$app->db->masterPdo->query("SELECT * FROM transactions WHERE amount = " . $pdo_quote);
    }

    public function actionControl()
    {
        $unsafe_input = Yii::$app->request->get('amount');
        
        // ruleid: AIK_yii-sql-injection
        User::find()->where("balance > " . $unsafe_input)->all();
    }
}

class ParameterBindingTestController extends Controller
{
    public function actionTestQueryBuilderSafe()
    {
        $request = Yii::$app->request;
        $username = $request->post('username');
        $status = $request->get('status');

        // ok: AIK_yii-sql-injection
        User::find()->where(['username' => $username])->one();

        // ok: AIK_yii-sql-injection
        User::find()->andWhere(['like', 'username', $username])->all();

        // ok: AIK_yii-sql-injection
        User::find()->orWhere('status = :status', [':status' => $status])->all();
    }

    public function actionTestCommandBuilderSafe()
    {
        $id = Yii::$app->request->get('id');
        $email = Yii::$app->request->post('email');

        // ok: AIK_yii-sql-injection
        Yii::$app->db->createCommand('SELECT * FROM users WHERE id = :id')
            ->bindValue(':id', $id)
            ->queryOne();

        // ok: AIK_yii-sql-injection
        Yii::$app->db->createCommand('UPDATE users SET email = :email WHERE id = :id', [
            ':email' => $email,
            ':id' => $id
        ])->execute();

        // ok: AIK_yii-sql-injection
        Yii::$app->db->createCommand()->update('users', ['email' => $email], ['id' => $id])->execute();
        
        // ok: AIK_yii-sql-injection
        Yii::$app->db->createCommand()->delete('users', ['email' => $email])->execute();
    }

    public function actionTestActiveRecordBulkSafe()
    {
        $role = Yii::$app->request->post('role');
        $banned = Yii::$app->request->post('is_banned');

        // ok: AIK_yii-sql-injection
        User::updateAll(['status' => 0], ['role' => $role]);

        // ok: AIK_yii-sql-injection
        User::deleteAll('is_banned = :banned', [':banned' => $banned]);
    }
    
    public function actionTestJoinsSafe()
    {
        $roleName = Yii::$app->request->get('role_name');
        
        // ok: AIK_yii-sql-injection
        User::find()
            ->innerJoinWith('role')
            ->onCondition(['role.name' => $roleName])
            ->all();
            
        // ok: AIK_yii-sql-injection
        User::find()
            ->joinWith('profile')
            ->andOnCondition('profile.type = :type', [':type' => $roleName])
            ->all();
    }
}

class ConnectionManager extends ActiveRecord
{

    public function updateConnections(?array $connections, $model, $className, array $attributes = [])
    {
        $conModel = new $className();

        $conditions = [
            'ref_table_id' => $model::tableName(),
            'ref_rec_id'   => $model->primaryKey,
        ];

        if ($conModel->hasAttribute('location_id') && !empty($attributes['location_id'])) {
            $conditions['location_id'] = $attributes['location_id'];
        }

        // ok: AIK_yii-sql-injection
        $conModel::deleteAll($conditions);

        // ok: AIK_yii-sql-injection
        $conModel::deleteAll(['status' => $attributes['status'] ?? 1]);

        // ok: AIK_yii-sql-injection
        self::updateAll(
            array('updated_at' => time()),
            array('type' => $attributes['type'])
        );
    }

    public function updateConnectionsVulnerable($attributes)
    {
        // ruleid: AIK_yii-sql-injection
        self::deleteAll("location_id = " . $attributes['location_id']);
    }
}

class CustomActiveRecordHelper extends ActiveRecord
{

    public static function deleteAllWithEventsSafe(array $condition): int
    {
        // ok: AIK_yii-sql-injection
        $query = static::find()->where($condition);
        
        return 0;
    }


    public static function deleteNullableEvents(?array $condition): int
    {
        if ($condition === null) {
            return 0;
        }

        // ok: AIK_yii-sql-injection
        $query = static::find()->where($condition);

        return 0;
    }


    public static function deleteAllWithEventsVulnerable($condition): int
    {
        // ruleid: AIK_yii-sql-injection
        $query = static::find()->where($condition);

        return 0;
    }
}

class DualFlowTestModel extends ActiveRecord
{
    /**
     * Test demonstrating safe array flows alongside vulnerable string flows.
     */
    public function processBatchRequests(array $safeAttributes, $rawInput)
    {
        $request = Yii::$app->request;
        $userStatus = $request->get('status');
        $userRole = $request->post('role');

        // ok: AIK_yii-sql-injection
        $q1 = static::find()->where($safeAttributes)->all();

        // ok: AIK_yii-sql-injection
        $q2 = static::find()->where(['status' => $userStatus, 'role' => $userRole])->all();

        // ok: AIK_yii-sql-injection
        $q3 = static::find()->andWhere(array('status' => $userStatus))->all();

        $conditions = ['status' => 1];
        if (!empty($userRole)) {
            $conditions['role'] = $userRole;
        }
        // ok: AIK_yii-sql-injection
        static::deleteAll($conditions);

        // ok: AIK_yii-sql-injection
        $q4 = static::find()->where('status = :status AND role = :role', [
            ':status' => $userStatus,
            ':role'   => $userRole
        ])->all();


        // ruleid: AIK_yii-sql-injection
        $v1 = static::find()->where("status = " . $userStatus)->all();

        // ruleid: AIK_yii-sql-injection
        $v2 = static::find()->andWhere("role = '" . $rawInput . "'")->all();

        // ruleid: AIK_yii-sql-injection
        static::deleteAll("status = " . $userStatus . " AND role = '" . $userRole . "'");

        $dangerSql = "status = " . $request->get('status');
        // ruleid: AIK_yii-sql-injection
        static::updateAll(['updated_at' => time()], $dangerSql);
    }
}
