import * as pulumi from "@pulumi/pulumi";
import * as azure_native from "@pulumi/azure-native";

// ok: AIK_js_pulumi-storage-account-with-public-access
const storageAccount = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    allowBlobPublicAccess: false,
    allowSharedKeyAccess: true,
    defaultToOAuthAuthentication: false,
    encryption: {
        keySource: azure_native.storage.KeySource.Microsoft_Storage,
        requireInfrastructureEncryption: false,
        services: {
            blob: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
            file: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
        },
    },
    extendedLocation: {
        name: "losangeles001",
        type: azure_native.storage.ExtendedLocationTypes.EdgeZone,
    },
    isHnsEnabled: true,
    isSftpEnabled: true,
    keyPolicy: {
        keyExpirationPeriodInDays: 20,
    },
    kind: azure_native.storage.Kind.Storage,
    location: "eastus",
    minimumTlsVersion: azure_native.storage.MinimumTlsVersion.TLS1_2,
    resourceGroupName: "res9101",
    routingPreference: {
        publishInternetEndpoints: true,
        publishMicrosoftEndpoints: true,
        routingChoice: azure_native.storage.RoutingChoice.MicrosoftRouting,
    },
    sasPolicy: {
        expirationAction: azure_native.storage.ExpirationAction.Log,
        sasExpirationPeriod: "1.15:59:59",
    },
    sku: {
        name: azure_native.storage.SkuName.Standard_GRS,
    },
    tags: {
        key1: "value1",
        key2: "value2",
    },
});

const storageAccount2 = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    allowBlobPublicAccess: false,
    allowSharedKeyAccess: true,
    encryption: {
        keySource: azure_native.storage.KeySource.Microsoft_Storage,
        requireInfrastructureEncryption: false,
        services: {
            blob: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
            file: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
        },
    },
    extendedLocation: {
        name: "losangeles001",
        type: azure_native.storage.ExtendedLocationTypes.EdgeZone,
    },
    isHnsEnabled: true,
    keyPolicy: {
        keyExpirationPeriodInDays: 20,
    },
    kind: azure_native.storage.Kind.Storage,
    location: "eastus",
    minimumTlsVersion: azure_native.storage.MinimumTlsVersion.TLS1_2,
// ok: AIK_js_pulumi-storage-account-with-public-access
    publicNetworkAccess: azure_native.storage.PublicNetworkAccess.Disabled,
    resourceGroupName: "res9101",
    routingPreference: {
        publishInternetEndpoints: true,
        publishMicrosoftEndpoints: true,
        routingChoice: azure_native.storage.RoutingChoice.MicrosoftRouting,
    },
    sasPolicy: {
        expirationAction: azure_native.storage.ExpirationAction.Log,
        sasExpirationPeriod: "1.15:59:59",
    },
    sku: {
        name: azure_native.storage.SkuName.Standard_GRS,
    },
    tags: {
        key1: "value1",
        key2: "value2",
    },
});

const storageAccount3 = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    allowBlobPublicAccess: false,
    allowSharedKeyAccess: true,
    encryption: {
        keySource: azure_native.storage.KeySource.Microsoft_Storage,
        requireInfrastructureEncryption: false,
        services: {
            blob: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
            file: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
        },
    },
    extendedLocation: {
        name: "losangeles001",
        type: azure_native.storage.ExtendedLocationTypes.EdgeZone,
    },
    isHnsEnabled: true,
    keyPolicy: {
        keyExpirationPeriodInDays: 20,
    },
    kind: azure_native.storage.Kind.Storage,
    location: "eastus",
    minimumTlsVersion: azure_native.storage.MinimumTlsVersion.TLS1_2,
// ruleid: AIK_js_pulumi-storage-account-with-public-access
    publicNetworkAccess: azure_native.storage.PublicNetworkAccess.Enabled,
    resourceGroupName: "res9101",
    routingPreference: {
        publishInternetEndpoints: true,
        publishMicrosoftEndpoints: true,
        routingChoice: azure_native.storage.RoutingChoice.MicrosoftRouting,
    },
    sasPolicy: {
        expirationAction: azure_native.storage.ExpirationAction.Log,
        sasExpirationPeriod: "1.15:59:59",
    },
    sku: {
        name: azure_native.storage.SkuName.Standard_GRS,
    },
    tags: {
        key1: "value1",
        key2: "value2",
    },
});

const storageAccount4 = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    allowBlobPublicAccess: false,
    allowSharedKeyAccess: true,
    encryption: {
        keySource: azure_native.storage.KeySource.Microsoft_Storage,
        requireInfrastructureEncryption: false,
        services: {
            blob: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
            file: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
        },
    },
    extendedLocation: {
        name: "losangeles001",
        type: azure_native.storage.ExtendedLocationTypes.EdgeZone,
    },
    isHnsEnabled: true,
    keyPolicy: {
        keyExpirationPeriodInDays: 20,
    },
    kind: azure_native.storage.Kind.Storage,
    location: "eastus",
    minimumTlsVersion: azure_native.storage.MinimumTlsVersion.TLS1_2,
// ruleid: AIK_js_pulumi-storage-account-with-public-access
    publicNetworkAccess: "Enabled",
    resourceGroupName: "res9101",
    routingPreference: {
        publishInternetEndpoints: true,
        publishMicrosoftEndpoints: true,
        routingChoice: azure_native.storage.RoutingChoice.MicrosoftRouting,
    },
    sasPolicy: {
        expirationAction: azure_native.storage.ExpirationAction.Log,
        sasExpirationPeriod: "1.15:59:59",
    },
    sku: {
        name: azure_native.storage.SkuName.Standard_GRS,
    },
    tags: {
        key1: "value1",
        key2: "value2",
    },
});

const storageAccount5 = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    allowBlobPublicAccess: false,
    allowSharedKeyAccess: true,
    encryption: {
        keySource: azure_native.storage.KeySource.Microsoft_Storage,
        requireInfrastructureEncryption: false,
        services: {
            blob: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
            file: {
                enabled: true,
                keyType: azure_native.storage.KeyType.Account,
            },
        },
    },
    extendedLocation: {
        name: "losangeles001",
        type: azure_native.storage.ExtendedLocationTypes.EdgeZone,
    },
    isHnsEnabled: true,
    keyPolicy: {
        keyExpirationPeriodInDays: 20,
    },
    kind: azure_native.storage.Kind.Storage,
    location: "eastus",
    minimumTlsVersion: azure_native.storage.MinimumTlsVersion.TLS1_2,
// ok: AIK_js_pulumi-storage-account-with-public-access
    publicNetworkAccess: "Disabled",
    resourceGroupName: "res9101",
    routingPreference: {
        publishInternetEndpoints: true,
        publishMicrosoftEndpoints: true,
        routingChoice: azure_native.storage.RoutingChoice.MicrosoftRouting,
    },
    sasPolicy: {
        expirationAction: azure_native.storage.ExpirationAction.Log,
        sasExpirationPeriod: "1.15:59:59",
    },
    sku: {
        name: azure_native.storage.SkuName.Standard_GRS,
    },
    tags: {
        key1: "value1",
        key2: "value2",
    },
});