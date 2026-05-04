import pulumi
import pulumi_azure_native as azure_native

# Example Key Vault and Key (you must create or reference these)
key_vault_id = "/subscriptions/<sub-id>/resourceGroups/<rg-name>/providers/Microsoft.KeyVault/vaults/<keyvault-name>"
key_url = "https://<keyvault-name>.vault.azure.net/keys/<key-name>/<version>"

# ruleid: AIK_python_pulumi_disk_encryption
disk = azure_native.compute.Disk("diskResource",
    creation_data={
        "create_option": "string",
        "elastic_san_resource_id": "string",
        "gallery_image_reference": {
            "community_gallery_image_id": "string",
            "id": "string",
            "lun": 0,
            "shared_gallery_image_id": "string",
        }
    },
    encryption={
        "disk_encryption_set_id": "string",
        "type": "string",
    },
    extended_location={
        "name": "string",
        "type": "string",
    })

# ruleid: AIK_python_pulumi_disk_encryption
disk = azure_native.compute.Disk("diskResource",
    creation_data={
        "create_option": "string",
        "elastic_san_resource_id": "string",
        "gallery_image_reference": {
            "community_gallery_image_id": "string",
            "id": "string",
            "lun": 0,
            "shared_gallery_image_id": "string",
        }
    },
    encryption={
        "disk_encryption_set_id": "string",
        "type": "string",
    },
    encryption_settings_collection={
        "enabled": False,
        "encryption_settings": [{
            "disk_encryption_key": {
                "secret_url": "string",
                "source_vault": {
                    "id": "string",
                },
            },
            "key_encryption_key": {
                "key_url": "string",
                "source_vault": {
                    "id": "string",
                },
            },
        }],
        "encryption_settings_version": "string",
    },
    extended_location={
        "name": "string",
        "type": "string",
    })

# ok: AIK_python_pulumi_disk_encryption
disk = azure_native.compute.Disk("diskResource",
    creation_data={
        "create_option": "string",
        "elastic_san_resource_id": "string",
        "gallery_image_reference": {
            "community_gallery_image_id": "string",
            "id": "string",
            "lun": 0,
            "shared_gallery_image_id": "string",
        }
    },
    encryption={
        "disk_encryption_set_id": "string",
        "type": "string",
    },
    encryption_settings_collection={
        "enabled": True,
        "encryption_settings": [{
            "disk_encryption_key": {
                "secret_url": "string",
                "source_vault": {
                    "id": "string",
                },
            },
            "key_encryption_key": {
                "key_url": "string",
                "source_vault": {
                    "id": "string",
                },
            },
        }],
        "encryption_settings_version": "string",
    },
    extended_location={
        "name": "string",
        "type": "string",
    })