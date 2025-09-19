import * as pulumi from "@pulumi/pulumi";
import * as azure_native from "@pulumi/azure-native";

const server = new azure_native.dbforpostgresql.Server("server", {
    administratorLogin: "administratorlogin",
    administratorLoginPassword: "examplepassword",
    authConfig: {
        activeDirectoryAuth: azure_native.dbforpostgresql.ActiveDirectoryAuthEnum.Enabled,
        passwordAuth: azure_native.dbforpostgresql.PasswordAuthEnum.Enabled,
        tenantId: "tttttt-tttt-tttt-tttt-tttttttttttt",
    },
    availabilityZone: "1",
    backup: {
        backupRetentionDays: 7,
// ruleid: AIK_js_pulumi-postgres-with-no-geo-redundant-backups
        geoRedundantBackup: azure_native.dbforpostgresql.GeoRedundantBackupEnum.Disabled,
    },
    createMode: azure_native.dbforpostgresql.CreateMode.Create,
    dataEncryption: {
        type: azure_native.dbforpostgresql.ArmServerKeyType.SystemManaged,
    },
    highAvailability: {
        mode: azure_native.dbforpostgresql.HighAvailabilityMode.ZoneRedundant,
    },
    location: "westus",
    network: {
        delegatedSubnetResourceId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/virtualNetworks/examplevirtualnetwork/subnets/examplesubnet",
        privateDnsZoneArmResourceId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourcegroups/exampleresourcegroup/providers/Microsoft.Network/privateDnsZones/exampleprivatednszone.postgres.database.azure.com",
    },
    resourceGroupName: "exampleresourcegroup",
    serverName: "exampleserver",
    sku: {
        name: "Standard_D4ds_v5",
        tier: azure_native.dbforpostgresql.SkuTier.GeneralPurpose,
    },
    storage: {
        autoGrow: azure_native.dbforpostgresql.StorageAutoGrow.Disabled,
        storageSizeGB: 512,
        tier: azure_native.dbforpostgresql.AzureManagedDiskPerformanceTiers.P20,
    },
    version: azure_native.dbforpostgresql.ServerVersion.ServerVersion_16,
});

const server2 = new azure_native.dbforpostgresql.Server("server", {
    administratorLogin: "administratorlogin",
    administratorLoginPassword: "examplepassword",
    availabilityZone: "1",
    backup: {
        backupRetentionDays: 7,
// ruleid: AIK_js_pulumi-postgres-with-no-geo-redundant-backups
        geoRedundantBackup: azure_native.dbforpostgresql.GeoRedundantBackupEnum.Disabled,
    },
    createMode: azure_native.dbforpostgresql.CreateMode.Create,
    dataEncryption: {
        geoBackupKeyURI: "",
        geoBackupUserAssignedIdentityId: "",
        primaryKeyURI: "https://exampleprimarykeyvault.vault.azure.net/keys/examplekey/xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
        primaryUserAssignedIdentityId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.ManagedIdentity/userAssignedIdentities/exampleprimaryidentity",
        type: azure_native.dbforpostgresql.ArmServerKeyType.AzureKeyVault,
    },
    highAvailability: {
        mode: azure_native.dbforpostgresql.HighAvailabilityMode.ZoneRedundant,
    },
    identity: {
        type: azure_native.dbforpostgresql.IdentityType.UserAssigned,
        userAssignedIdentities: {
            "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.ManagedIdentity/userAssignedIdentities/exampleprimaryidentity": {},
        },
    },
    location: "westus",
    network: {
        delegatedSubnetResourceId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/virtualNetworks/examplevirtualnetwork/subnets/examplesubnet",
        privateDnsZoneArmResourceId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourcegroups/exampleresourcegroup/providers/Microsoft.Network/privateDnsZones/exampleprivatednszone.postgres.database.azure.com",
    },
    resourceGroupName: "exampleresourcegroup",
    serverName: "exampleserver",
    sku: {
        name: "Standard_D4ds_v5",
        tier: azure_native.dbforpostgresql.SkuTier.GeneralPurpose,
    },
    storage: {
        autoGrow: azure_native.dbforpostgresql.StorageAutoGrow.Disabled,
        storageSizeGB: 512,
        tier: azure_native.dbforpostgresql.AzureManagedDiskPerformanceTiers.P20,
    },
    version: azure_native.dbforpostgresql.ServerVersion.ServerVersion_16,
});

const server3 = new azure_native.dbforpostgresql.Server("server", {
    administratorLogin: "administratorlogin",
    administratorLoginPassword: "examplepassword",
    availabilityZone: "1",
    backup: {
        backupRetentionDays: 7,
// ok: AIK_js_pulumi-postgres-with-no-geo-redundant-backups
        geoRedundantBackup: azure_native.dbforpostgresql.GeoRedundantBackupEnum.Enabled,
    },
    createMode: azure_native.dbforpostgresql.CreateMode.Create,
    highAvailability: {
        mode: azure_native.dbforpostgresql.HighAvailabilityMode.ZoneRedundant,
    },
    location: "westus",
    network: {
        delegatedSubnetResourceId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/virtualNetworks/examplevirtualnetwork/subnets/examplesubnet",
        privateDnsZoneArmResourceId: "/subscriptions/ffffffff-ffff-ffff-ffff-ffffffffffff/resourceGroups/exampleresourcegroup/providers/Microsoft.Network/privateDnsZones/exampleprivatednszone.private.postgres.database",
    },
    resourceGroupName: "exampleresourcegroup",
    serverName: "exampleserver",
    sku: {
        name: "Standard_D4ds_v5",
        tier: azure_native.dbforpostgresql.SkuTier.GeneralPurpose,
    },
    storage: {
        autoGrow: azure_native.dbforpostgresql.StorageAutoGrow.Disabled,
        storageSizeGB: 512,
        tier: azure_native.dbforpostgresql.AzureManagedDiskPerformanceTiers.P20,
    },
    tags: {
        VNetServer: "1",
    },
    version: azure_native.dbforpostgresql.ServerVersion.ServerVersion_16,
});