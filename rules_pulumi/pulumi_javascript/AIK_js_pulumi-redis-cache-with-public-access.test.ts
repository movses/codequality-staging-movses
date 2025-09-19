import * as pulumi from "@pulumi/pulumi";
import * as azure_native from "@pulumi/azure-native";

const redis = new azure_native.redis.Redis("redis", {
    enableNonSslPort: true,
    location: "East US",
    minimumTlsVersion: azure_native.redis.TlsVersion.TlsVersion_1_2,
    name: "cache1",
// ruleid: AIK_js_pulumi-redis-cache-with-public-access
    publicNetworkAccess: "Enabled",
    redisConfiguration: {
        maxmemoryPolicy: "allkeys-lru",
    },
    redisVersion: "4",
    replicasPerPrimary: 2,
    resourceGroupName: "rg1",
    shardCount: 2,
    sku: {
        capacity: 1,
        family: azure_native.redis.SkuFamily.P,
        name: azure_native.redis.SkuName.Premium,
    },
    staticIP: "192.168.0.5",
    subnetId: "/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones: ["1"],
});

const redis2 = new azure_native.redis.Redis("redis", {
    enableNonSslPort: true,
    location: "East US",
    minimumTlsVersion: azure_native.redis.TlsVersion.TlsVersion_1_2,
    name: "cache1",
// ok: AIK_js_pulumi-redis-cache-with-public-access
    publicNetworkAccess: "Disabled",
    redisConfiguration: {
        maxmemoryPolicy: "allkeys-lru",
    },
    replicasPerPrimary: 2,
    resourceGroupName: "rg1",
    shardCount: 2,
    sku: {
        capacity: 1,
        family: azure_native.redis.SkuFamily.P,
        name: azure_native.redis.SkuName.Premium,
    },
    staticIP: "192.168.0.5",
    subnetId: "/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zonalAllocationPolicy: azure_native.redis.ZonalAllocationPolicy.Automatic,
});

const redis3 = new azure_native.redis.Redis("redis", {
    enableNonSslPort: true,
    location: "East US",
    minimumTlsVersion: azure_native.redis.TlsVersion.TlsVersion_1_2,
    name: "cache1",
// ok: AIK_js_pulumi-redis-cache-with-public-access
    publicNetworkAccess: azure_native.redis.PublicNetworkAccess.Disabled,
    redisConfiguration: {
        maxmemoryPolicy: "allkeys-lru",
    },
    replicasPerPrimary: 2,
    resourceGroupName: "rg1",
    shardCount: 2,
    sku: {
        capacity: 1,
        family: azure_native.redis.SkuFamily.P,
        name: azure_native.redis.SkuName.Premium,
    },
    staticIP: "192.168.0.5",
    subnetId: "/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones: ["1"],
});

const redis4 = new azure_native.redis.Redis("redis", {
    enableNonSslPort: true,
    location: "East US",
    minimumTlsVersion: azure_native.redis.TlsVersion.TlsVersion_1_2,
    name: "cache1",
// ruleid: AIK_js_pulumi-redis-cache-with-public-access
    publicNetworkAccess: azure_native.redis.PublicNetworkAccess.Enabled,
    redisConfiguration: {
        maxmemoryPolicy: "allkeys-lru",
    },
    redisVersion: "Latest",
    replicasPerPrimary: 2,
    resourceGroupName: "rg1",
    shardCount: 2,
    sku: {
        capacity: 1,
        family: azure_native.redis.SkuFamily.P,
        name: azure_native.redis.SkuName.Premium,
    },
    staticIP: "192.168.0.5",
    subnetId: "/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones: ["1"],
});

// ruleid: AIK_js_pulumi-redis-cache-with-public-access
const redis5 = new azure_native.redis.Redis("redis", {
    enableNonSslPort: true,
    location: "East US",
    minimumTlsVersion: azure_native.redis.TlsVersion.TlsVersion_1_2,
    name: "cache1",
    redisConfiguration: {
        maxmemoryPolicy: "allkeys-lru",
    },
    redisVersion: "Latest",
    replicasPerPrimary: 2,
    resourceGroupName: "rg1",
    shardCount: 2,
    sku: {
        capacity: 1,
        family: azure_native.redis.SkuFamily.P,
        name: azure_native.redis.SkuName.Premium,
    },
    staticIP: "192.168.0.5",
    subnetId: "/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones: ["1"],
});