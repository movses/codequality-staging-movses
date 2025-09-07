import pulumi
import pulumi_azure_native as azure_native

storage_account = azure_native.storage.StorageAccount("storageAccount",
    account_name="sto4445",
    allow_blob_public_access=False,
    allow_shared_key_access=True,
    encryption={
        "key_source": azure_native.storage.KeySource.MICROSOFT_STORAGE,
        "require_infrastructure_encryption": False,
        "services": {
            "blob": {
                "enabled": True,
                "key_type": azure_native.storage.KeyType.ACCOUNT,
            },
            "file": {
                "enabled": True,
                "key_type": azure_native.storage.KeyType.ACCOUNT,
            },
        },
    },
    extended_location={
        "name": "losangeles001",
        "type": azure_native.storage.ExtendedLocationTypes.EDGE_ZONE,
    },
    is_hns_enabled=True,
    key_policy={
        "key_expiration_period_in_days": 20,
    },
    kind=azure_native.storage.Kind.STORAGE,
    location="eastus",
    minimum_tls_version=azure_native.storage.MinimumTlsVersion.TLS1_2,
# ok: AIK_python_pulumi-storage-account-with-public-access
    public_network_access=azure_native.storage.PublicNetworkAccess.DISABLED,
    resource_group_name="res9101",
    routing_preference={
        "publish_internet_endpoints": True,
        "publish_microsoft_endpoints": True,
        "routing_choice": azure_native.storage.RoutingChoice.MICROSOFT_ROUTING,
    },
    sas_policy={
        "expiration_action": azure_native.storage.ExpirationAction.LOG,
        "sas_expiration_period": "1.15:59:59",
    },
    sku={
        "name": azure_native.storage.SkuName.STANDARD_GRS,
    },
    tags={
        "key1": "value1",
        "key2": "value2",
    })

storage_account2 = azure_native.storage.StorageAccount("storageAccount",
    account_name="sto4455",
    allow_blob_public_access=False,
    allow_shared_key_access=True,
    encryption={
        "key_source": azure_native.storage.KeySource.MICROSOFT_STORAGE,
        "require_infrastructure_encryption": False,
        "services": {
            "blob": {
                "enabled": True,
                "key_type": azure_native.storage.KeyType.ACCOUNT,
            },
            "file": {
                "enabled": True,
                "key_type": azure_native.storage.KeyType.ACCOUNT,
            },
        },
    },
    extended_location={
        "name": "losangeles001",
        "type": azure_native.storage.ExtendedLocationTypes.EDGE_ZONE,
    },
    is_hns_enabled=True,
    key_policy={
        "key_expiration_period_in_days": 20,
    },
    kind=azure_native.storage.Kind.STORAGE,
    location="eastus",
    minimum_tls_version=azure_native.storage.MinimumTlsVersion.TLS1_2,
# ruleid: AIK_python_pulumi-storage-account-with-public-access
    public_network_access=azure_native.storage.PublicNetworkAccess.ENABLED,
    resource_group_name="res9101",
    routing_preference={
        "publish_internet_endpoints": True,
        "publish_microsoft_endpoints": True,
        "routing_choice": azure_native.storage.RoutingChoice.MICROSOFT_ROUTING,
    },
    sas_policy={
        "expiration_action": azure_native.storage.ExpirationAction.LOG,
        "sas_expiration_period": "1.15:59:59",
    },
    sku={
        "name": azure_native.storage.SkuName.STANDARD_GRS,
    },
    tags={
        "key1": "value1",
        "key2": "value2",
    })

storage_account2 = azure_native.storage.StorageAccount("storageAccount",
    account_name="sto4455",
    allow_blob_public_access=False,
    allow_shared_key_access=True,
    encryption={
        "key_source": azure_native.storage.KeySource.MICROSOFT_STORAGE,
        "require_infrastructure_encryption": False,
        "services": {
            "blob": {
                "enabled": True,
                "key_type": azure_native.storage.KeyType.ACCOUNT,
            },
            "file": {
                "enabled": True,
                "key_type": azure_native.storage.KeyType.ACCOUNT,
            },
        },
    },
    extended_location={
        "name": "losangeles001",
        "type": azure_native.storage.ExtendedLocationTypes.EDGE_ZONE,
    },
    is_hns_enabled=True,
    key_policy={
        "key_expiration_period_in_days": 20,
    },
    kind=azure_native.storage.Kind.STORAGE,
    location="eastus",
    minimum_tls_version=azure_native.storage.MinimumTlsVersion.TLS1_2,
# ruleid: AIK_python_pulumi-storage-account-with-public-access
    public_network_access="Enabled",
    resource_group_name="res9101",
    routing_preference={
        "publish_internet_endpoints": True,
        "publish_microsoft_endpoints": True,
        "routing_choice": azure_native.storage.RoutingChoice.MICROSOFT_ROUTING,
    },
    sas_policy={
        "expiration_action": azure_native.storage.ExpirationAction.LOG,
        "sas_expiration_period": "1.15:59:59",
    },
    sku={
        "name": azure_native.storage.SkuName.STANDARD_GRS,
    },
    tags={
        "key1": "value1",
        "key2": "value2",
    })