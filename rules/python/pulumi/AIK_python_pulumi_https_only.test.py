import pulumi
import pulumi_azure_native as azure_native

# ruleid: AIK_python_pulumi_https_only
storage_account = azure_native.storage.StorageAccount("storageAccount",
    account_name="sto4445",
    enable_extended_groups=True,
    enable_https_traffic_only=False,
    enable_nfs_v3=True,
    is_hns_enabled=True,
    kind=azure_native.storage.Kind.BLOCK_BLOB_STORAGE,
    location="eastus",
    network_rule_set={
        "bypass": azure_native.storage.Bypass.AZURE_SERVICES,
        "default_action": azure_native.storage.DefaultAction.ALLOW,
        "ip_rules": [],
        "virtual_network_rules": [{
            "virtual_network_resource_id": "/subscriptions/{subscription-id}/resourceGroups/res9101/providers/Microsoft.Network/virtualNetworks/net123/subnets/subnet12",
        }],
    },
    resource_group_name="res9101",
    sku={
        "name": azure_native.storage.SkuName.PREMIUM_LRS,
    })

# ok: AIK_python_pulumi_https_only
storage_account2 = azure_native.storage.StorageAccount("storageAccount",
    account_name="sto4445",
    enable_extended_groups=True,
    enable_https_traffic_only=True,
    enable_nfs_v3=True)

# ok: AIK_python_pulumi_https_only
storage_account2 = azure_native.storage.StorageAccount("storageAccount",
    account_name="sto4445",
    enable_extended_groups=True,
    enable_nfs_v3=True)