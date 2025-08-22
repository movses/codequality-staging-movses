import pulumi
import pulumi_azure_native as azure_native

redis = azure_native.redis.Redis("redis",
    enable_non_ssl_port=True,
    location="East US",
    minimum_tls_version=azure_native.redis.TlsVersion.TLS_VERSION_1_2,
    name="cache1",
# ruleid: AIK_python_pulumi-redis-cache-with-public-access
    public_network_access="Enabled",
    redis_configuration={
        "maxmemory_policy": "allkeys-lru",
    },
    redis_version="4",
    replicas_per_primary=2,
    resource_group_name="rg1",
    shard_count=2,
    sku={
        "capacity": 1,
        "family": azure_native.redis.SkuFamily.P,
        "name": azure_native.redis.SkuName.PREMIUM,
    },
    static_ip="192.168.0.5",
    subnet_id="/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones=["1"])

redis2 = azure_native.redis.Redis("redis",
    enable_non_ssl_port=True,
    location="East US",
    minimum_tls_version=azure_native.redis.TlsVersion.TLS_VERSION_1_2,
    name="cache1",
# ok: AIK_python_pulumi-redis-cache-with-public-access
    public_network_access="Disabled",
    redis_configuration={
        "maxmemory_policy": "allkeys-lru",
    },
    replicas_per_primary=2,
    resource_group_name="rg1",
    shard_count=2,
    sku={
        "capacity": 1,
        "family": azure_native.redis.SkuFamily.P,
        "name": azure_native.redis.SkuName.PREMIUM,
    },
    static_ip="192.168.0.5",
    subnet_id="/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zonal_allocation_policy=azure_native.redis.ZonalAllocationPolicy.AUTOMATIC)

redis3 = azure_native.redis.Redis("redis",
    enable_non_ssl_port=True,
    location="East US",
    minimum_tls_version=azure_native.redis.TlsVersion.TLS_VERSION_1_2,
    name="cache1",
# ruleid: AIK_python_pulumi-redis-cache-with-public-access
    public_network_access=azure_native.redis.PublicNetworkAccess.ENABLED,
    redis_configuration={
        "maxmemory_policy": "allkeys-lru",
    },
    replicas_per_primary=2,
    resource_group_name="rg1",
    shard_count=2,
    sku={
        "capacity": 1,
        "family": azure_native.redis.SkuFamily.P,
        "name": azure_native.redis.SkuName.PREMIUM,
    },
    static_ip="192.168.0.5",
    subnet_id="/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones=["1"])

redis4 = azure_native.redis.Redis("redis",
    enable_non_ssl_port=True,
    location="East US",
    minimum_tls_version=azure_native.redis.TlsVersion.TLS_VERSION_1_2,
    name="cache1",
# ok: AIK_python_pulumi-redis-cache-with-public-access
    public_network_access=azure_native.redis.PublicNetworkAccess.DISABLED,
    redis_configuration={
        "maxmemory_policy": "allkeys-lru",
    },
    redis_version="Latest",
    replicas_per_primary=2,
    resource_group_name="rg1",
    shard_count=2,
    sku={
        "capacity": 1,
        "family": azure_native.redis.SkuFamily.P,
        "name": azure_native.redis.SkuName.PREMIUM,
    },
    static_ip="192.168.0.5",
    subnet_id="/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones=["1"])

# ruleid: AIK_python_pulumi-redis-cache-with-public-access
redis5 = azure_native.redis.Redis("redis",
    enable_non_ssl_port=True,
    location="East US",
    minimum_tls_version=azure_native.redis.TlsVersion.TLS_VERSION_1_2,
    name="cache1",
    redis_configuration={
        "maxmemory_policy": "allkeys-lru",
    },
    redis_version="Latest",
    replicas_per_primary=2,
    resource_group_name="rg1",
    shard_count=2,
    sku={
        "capacity": 1,
        "family": azure_native.redis.SkuFamily.P,
        "name": azure_native.redis.SkuName.PREMIUM,
    },
    static_ip="192.168.0.5",
    subnet_id="/subscriptions/subid/resourceGroups/rg2/providers/Microsoft.Network/virtualNetworks/network1/subnets/subnet1",
    zones=["1"])