resource "helm_release" "ingress_nginx" {
  name             = "ingress-nginx"
  repository       = "https://kubernetes.github.io/ingress-nginx"
  chart            = "ingress-nginx"
  create_namespace = false
  // ruleid: AIK_tf_k8s_cve_2025_1974_check
  version          = "4.12.0"
  timeout          = "1800"
}