import pulumi
import pulumi_azure_native as azure_native

registry = azure_native.containerregistry.Registry("registry",
# ruleid: AIK_python_pulumi-azure-registry-admin-enabled
    admin_user_enabled=True,
    location="westus",
    registry_name="myRegistry",
    resource_group_name="myResourceGroup",
    sku={
        "name": azure_native.containerregistry.SkuName.STANDARD,
    },
    tags={
        "key": "value",
    })

registry2 = azure_native.containerregistry.Registry("registry2",
# ok: AIK_python_pulumi-azure-registry-admin-enabled
    location="westus",
    registry_name="myRegistry",
    resource_group_name="myResourceGroup",
    sku={
        "name": azure_native.containerregistry.SkuName.STANDARD,
    },
    tags={
        "key": "value",
    },
    zone_redundancy=azure_native.containerregistry.ZoneRedundancy.ENABLED)