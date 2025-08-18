import * as pulumi from "@pulumi/pulumi";
import * as azure_native from "@pulumi/azure-native";

const registry = new azure_native.containerregistry.Registry("registry", {
  // ruleid: AIK_js_pulumi-azure-registry-admin-enabled
  adminUserEnabled: true,
  location: "westus",
  registryName: "myRegistry",
  resourceGroupName: "myResourceGroup",
  sku: {
    name: azure_native.containerregistry.SkuName.Standard,
  },
  tags: {
    key: "value",
  },
});

const registry2 = new azure_native.containerregistry.Registry("registry", {
  // ok: AIK_js_pulumi-azure-registry-admin-enabled
  adminUserEnabled: false,
  location: "westus",
  registryName: "myRegistry",
  resourceGroupName: "myResourceGroup",
  sku: {
    name: azure_native.containerregistry.SkuName.Standard,
  },
  tags: {
    key: "value",
  },
});

// ok: AIK_js_pulumi-azure-registry-admin-enabled
const registry2 = new azure_native.containerregistry.Registry("registry", {
  location: "westus",
  registryName: "myRegistry",
  resourceGroupName: "myResourceGroup",
  sku: {
    name: azure_native.containerregistry.SkuName.Standard,
  },
  tags: {
    key: "value",
  },
});
