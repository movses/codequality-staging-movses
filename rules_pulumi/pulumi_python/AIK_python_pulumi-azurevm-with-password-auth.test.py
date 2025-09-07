import pulumi
import pulumi_azure_native as azure_native

virtual_machine = azure_native.compute.VirtualMachine(
        f"6-VM-{region[:3]}-AZ{az}_",
        resource_group_name=resource_group_region.name,
        location=region,
        zones=[az],
        hardware_profile={"vm_size": "Standard_B1s"},
        network_profile={
            "network_interfaces": [{"id": region_az_nic.id}]
        },
        storage_profile={
            "image_reference": {
                "publisher": "Canonical",
                "offer": "0001-com-ubuntu-server-jammy",
                "sku": "22_04-lts",
                "version": "latest",
            },
            "os_disk": {
                "name": f"myosdisk-{region[:3]}-AZ{az}",
                "caching": "ReadWrite",
                "create_option": "FromImage",
                "managed_disk": {"storage_account_type": "Standard_LRS"},
                "disk_size_gb": 30,
                "delete_option": "Delete",
            }
        },
        os_profile={
            "computer_name": f"vm-{region}-{az}",
            "admin_username": "testadmin",
            "admin_password": "Password1234!",
            "linux_configuration": {
# ruleid: AIK_python_pulumi-azurevm-with-password-auth
                "disable_password_authentication": False,
            }
        })

virtual_machine2 = azure_native.compute.VirtualMachine(
        f"6-VM-{region[:3]}-AZ{az}_",
        resource_group_name=resource_group_region.name,
        location=region,
        zones=[az],
        hardware_profile={"vm_size": "Standard_B1s"},
        network_profile={
            "network_interfaces": [{"id": region_az_nic.id}]
        },
        storage_profile={
            "image_reference": {
                "publisher": "Canonical",
                "offer": "0001-com-ubuntu-server-jammy",
                "sku": "22_04-lts",
                "version": "latest",
            },
            "os_disk": {
                "name": f"myosdisk-{region[:3]}-AZ{az}",
                "caching": "ReadWrite",
                "create_option": "FromImage",
                "managed_disk": {"storage_account_type": "Standard_LRS"},
                "disk_size_gb": 30,
                "delete_option": "Delete",
            }
        },
        os_profile={
            "computer_name": f"vm-{region}-{az}",
            "admin_username": "testadmin",
            "admin_password": "Password1234!",
            "linux_configuration": {
# ok: AIK_python_pulumi-azurevm-with-password-auth
                "disable_password_authentication": True,
            }
        })