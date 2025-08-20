import * as pulumi from "@pulumi/pulumi";
import * as azure_native from "@pulumi/azure-native";

// ruleid: AIK_js_pulumi_https_only
const storageAccount = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    enableExtendedGroups: true,
    enableHttpsTrafficOnly: false,
    enableNfsV3: true,
    isHnsEnabled: true,
    kind: azure_native.storage.Kind.BlockBlobStorage,
    location: "eastus",
    networkRuleSet: {
        bypass: azure_native.storage.Bypass.AzureServices,
        defaultAction: azure_native.storage.DefaultAction.Allow,
        ipRules: [],
        virtualNetworkRules: [{
            virtualNetworkResourceId: "/subscriptions/{subscription-id}/resourceGroups/res9101/providers/Microsoft.Network/virtualNetworks/net123/subnets/subnet12",
        }],
    },
    resourceGroupName: "res9101",
    sku: {
        name: azure_native.storage.SkuName.Premium_LRS,
    },
});

// ok: AIK_js_pulumi_https_only
const storageAccount2 = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    enableExtendedGroups: true,
    enableHttpsTrafficOnly: true,
    enableNfsV3: true,
    isHnsEnabled: true,
    kind: azure_native.storage.Kind.BlockBlobStorage,
    location: "eastus",
    networkRuleSet: {
        bypass: azure_native.storage.Bypass.AzureServices,
        defaultAction: azure_native.storage.DefaultAction.Allow,
        ipRules: [],
        virtualNetworkRules: [{
            virtualNetworkResourceId: "/subscriptions/{subscription-id}/resourceGroups/res9101/providers/Microsoft.Network/virtualNetworks/net123/subnets/subnet12",
        }],
    },
    resourceGroupName: "res9101",
    sku: {
        name: azure_native.storage.SkuName.Premium_LRS,
    },
});

// ok: AIK_js_pulumi_https_only
const storageAccount3 = new azure_native.storage.StorageAccount("storageAccount", {
    accountName: "sto4445",
    enableExtendedGroups: true,
    enableNfsV3: true,
    isHnsEnabled: true,
    kind: azure_native.storage.Kind.BlockBlobStorage,
    location: "eastus",
    networkRuleSet: {
        bypass: azure_native.storage.Bypass.AzureServices,
        defaultAction: azure_native.storage.DefaultAction.Allow,
        ipRules: [],
        virtualNetworkRules: [{
            virtualNetworkResourceId: "/subscriptions/{subscription-id}/resourceGroups/res9101/providers/Microsoft.Network/virtualNetworks/net123/subnets/subnet12",
        }],
    },
    resourceGroupName: "res9101",
    sku: {
        name: azure_native.storage.SkuName.Premium_LRS,
    },
});

// ruleid: AIK_js_pulumi_https_only
const exampleaccountResourceResourceFromStorageaccount = new azure_native.storage.Account("exampleaccountResourceResourceFromStorageaccount", {
    accountTier: "string",
    resourceGroupName: "string",
    accountReplicationType: "string",
    isHnsEnabled: false,
    localUserEnabled: false,
    allowedCopyScope: "string",
    edgeZone: "string",
    httpsTrafficOnlyEnabled: false,
    identity: {
        type: "string",
        identityIds: ["string"],
        principalId: "string",
        tenantId: "string",
    },
});

// ok: AIK_js_pulumi_https_only
const exampleaccountResourceResourceFromStorageaccount2 = new azure_native.storage.Account("exampleaccountResourceResourceFromStorageaccount", {
    accountTier: "string",
    resourceGroupName: "string",
    accountReplicationType: "string",
    isHnsEnabled: false,
    localUserEnabled: false,
    allowedCopyScope: "string",
    crossTenantReplicationEnabled: false,
    customDomain: {
        name: "string",
        useSubdomain: false,
    },
    customerManagedKey: {
        userAssignedIdentityId: "string",
        keyVaultKeyId: "string",
        managedHsmKeyId: "string",
    },
    defaultToOauthAuthentication: false,
    dnsEndpointType: "string",
    edgeZone: "string",
    httpsTrafficOnlyEnabled: true,
    identity: {
        type: "string",
        identityIds: ["string"],
        principalId: "string",
        tenantId: "string",
    },
});

// ok: AIK_js_pulumi_https_only
const exampleaccountResourceResourceFromStorageaccount3 = new azure_native.storage.Account("exampleaccountResourceResourceFromStorageaccount", {
    accountTier: "string",
    resourceGroupName: "string",
    accountReplicationType: "string",
    isHnsEnabled: false,
    localUserEnabled: false,
    allowedCopyScope: "string",
    blobProperties: {
        changeFeedEnabled: false,
        changeFeedRetentionInDays: 0,
        containerDeleteRetentionPolicy: {
            days: 0,
        },
        corsRules: [{
            allowedHeaders: ["string"],
            allowedMethods: ["string"],
            allowedOrigins: ["string"],
            exposedHeaders: ["string"],
            maxAgeInSeconds: 0,
        }],
        defaultServiceVersion: "string",
        deleteRetentionPolicy: {
            days: 0,
            permanentDeleteEnabled: false,
        },
        lastAccessTimeEnabled: false,
        restorePolicy: {
            days: 0,
        },
        versioningEnabled: false,
    },
});