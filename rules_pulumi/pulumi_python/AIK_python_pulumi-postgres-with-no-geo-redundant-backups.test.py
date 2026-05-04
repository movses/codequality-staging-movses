import pulumi
import pulumi_azure_native as azure_native

server = azure_native.dbforpostgresql.Server("server",
    administrator_login="administratorlogin",
    administrator_login_password="examplepassword",
    auth_config={
        "active_directory_auth": azure_native.dbforpostgresql.ActiveDirectoryAuthEnum.ENABLED,
        "password_auth": azure_native.dbforpostgresql.PasswordAuthEnum.ENABLED,
        "tenant_id": "tttttt-tttt-tttt-tttt-tttttttttttt",
    },
    availability_zone="1",
    backup={
        "backup_retention_days": 7,
# ruleid: AIK_python_pulumi-postgres-with-no-geo-redundant-backups
        "geo_redundant_backup": azure_native.dbforpostgresql.GeoRedundantBackupEnum.DISABLED,
    },
    create_mode=azure_native.dbforpostgresql.CreateMode.CREATE,
    data_encryption={
        "type": azure_native.dbforpostgresql.ArmServerKeyType.SYSTEM_MANAGED,
    },
    high_availability={
        "mode": azure_native.dbforpostgresql.HighAvailabilityMode.ZONE_REDUNDANT,
    },
    location="westus",
    network={
        "delegated_subnet_resource_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/virtualNetworks/examplevirtualnetwork/subnets/examplesubnet",
        "private_dns_zone_arm_resource_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourcegroups/exampleresourcegroup/providers/Microsoft.Network/privateDnsZones/exampleprivatednszone.postgres.database.azure.com",
    },
    resource_group_name="exampleresourcegroup",
    server_name="exampleserver",
    sku={
        "name": "Standard_D4ds_v5",
        "tier": azure_native.dbforpostgresql.SkuTier.GENERAL_PURPOSE,
    },
    storage={
        "auto_grow": azure_native.dbforpostgresql.StorageAutoGrow.DISABLED,
        "storage_size_gb": 512,
        "tier": azure_native.dbforpostgresql.AzureManagedDiskPerformanceTiers.P20,
    },
    version=azure_native.dbforpostgresql.ServerVersion.SERVER_VERSION_16)

server_2 = azure_native.dbforpostgresql.Server("server",
    administrator_login="administratorlogin",
    administrator_login_password="examplepassword",
    availability_zone="1",
    backup={
        "backup_retention_days": 7,
# ruleid: AIK_python_pulumi-postgres-with-no-geo-redundant-backups
        "geo_redundant_backup": "Disabled",
    },
    create_mode=azure_native.dbforpostgresql.CreateMode.CREATE,
    data_encryption={
        "geo_backup_key_uri": "",
        "geo_backup_user_assigned_identity_id": "",
        "primary_key_uri": "https://exampleprimarykeyvault.vault.azure.net/keys/examplekey/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        "primary_user_assigned_identity_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.ManagedIdentity/userAssignedIdentities/exampleprimaryidentity",
        "type": azure_native.dbforpostgresql.ArmServerKeyType.AZURE_KEY_VAULT,
    },
    high_availability={
        "mode": azure_native.dbforpostgresql.HighAvailabilityMode.ZONE_REDUNDANT,
    },
    identity={
        "type": azure_native.dbforpostgresql.IdentityType.USER_ASSIGNED,
        "user_assigned_identities": {
            "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.ManagedIdentity/userAssignedIdentities/exampleprimaryidentity": {},
        },
    },
    location="westus",
    network={
        "delegated_subnet_resource_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/virtualNetworks/examplevirtualnetwork/subnets/examplesubnet",
        "private_dns_zone_arm_resource_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourcegroups/exampleresourcegroup/providers/Microsoft.Network/privateDnsZones/exampleprivatednszone.postgres.database.azure.com",
    },
    resource_group_name="exampleresourcegroup",
    server_name="exampleserver",
    sku={
        "name": "Standard_D4ds_v5",
        "tier": azure_native.dbforpostgresql.SkuTier.GENERAL_PURPOSE,
    },
    storage={
        "auto_grow": azure_native.dbforpostgresql.StorageAutoGrow.DISABLED,
        "storage_size_gb": 512,
        "tier": azure_native.dbforpostgresql.AzureManagedDiskPerformanceTiers.P20,
    },
    version=azure_native.dbforpostgresql.ServerVersion.SERVER_VERSION_16)

server3 = azure_native.dbforpostgresql.Server("server",
    administrator_login="administratorlogin",
    administrator_login_password="examplepassword",
    availability_zone="1",
    backup={
        "backup_retention_days": 7,
# ok: AIK_python_pulumi-postgres-with-no-geo-redundant-backups
        "geo_redundant_backup": azure_native.dbforpostgresql.GeoRedundantBackupEnum.ENABLED,
    },
    create_mode=azure_native.dbforpostgresql.CreateMode.CREATE,
    high_availability={
        "mode": azure_native.dbforpostgresql.HighAvailabilityMode.ZONE_REDUNDANT,
    },
    location="westus",
    network={
        "delegated_subnet_resource_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/virtualNetworks/examplevirtualnetwork/subnets/examplesubnet",
        "private_dns_zone_arm_resource_id": "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/privateDnsZones/exampleprivatednszone.private.postgres.database",
    },
    resource_group_name="exampleresourcegroup",
    server_name="exampleserver",
    sku={
        "name": "Standard_D4ds_v5",
        "tier": azure_native.dbforpostgresql.SkuTier.GENERAL_PURPOSE,
    },
    storage={
        "auto_grow": azure_native.dbforpostgresql.StorageAutoGrow.DISABLED,
        "storage_size_gb": 512,
        "tier": azure_native.dbforpostgresql.AzureManagedDiskPerformanceTiers.P20,
    },
    tags={
        "VNetServer": "1",
    },
    version=azure_native.dbforpostgresql.ServerVersion.SERVER_VERSION_16)