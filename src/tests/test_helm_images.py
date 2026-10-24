import os
import tempfile

from helm_images import find_helm_chart_images


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write(content)


def test_finds_image_string_in_values_yaml():
    with tempfile.TemporaryDirectory() as tmp:
        write(
            os.path.join(tmp, "mychart", "Chart.yaml"),
            "apiVersion: v2\nname: mychart\nversion: 0.1.0\n",
        )
        write(
            os.path.join(tmp, "mychart", "values.yaml"),
            "image: myrepo/myapp:1.2.3\n",
        )

        images = find_helm_chart_images(tmp)
        assert images == [("myrepo/myapp", "1.2.3")]


def test_finds_image_repository_tag_dict_shape():
    with tempfile.TemporaryDirectory() as tmp:
        write(os.path.join(tmp, "mychart", "Chart.yaml"), "name: mychart\n")
        write(
            os.path.join(tmp, "mychart", "values.yaml"),
            """
envoy:
  image:
    repository: envoyproxy/envoy
    tag: v1.27.0
""",
        )

        images = find_helm_chart_images(tmp)
        assert images == [("envoyproxy/envoy", "v1.27.0")]


def test_finds_hardcoded_sidecar_image_in_template():
    with tempfile.TemporaryDirectory() as tmp:
        write(os.path.join(tmp, "mychart", "Chart.yaml"), "name: mychart\n")
        write(os.path.join(tmp, "mychart", "values.yaml"), "replicaCount: 1\n")
        write(
            os.path.join(tmp, "mychart", "templates", "deployment.yaml"),
            """
spec:
  containers:
    - name: app
      image: "{{ .Values.image.repository }}:{{ .Values.image.tag }}"
    - name: envoy-sidecar
      image: envoyproxy/envoy:v1.28.0
""",
        )

        images = find_helm_chart_images(tmp)
        assert ("envoyproxy/envoy", "v1.28.0") in images
        # the templated app image must not be reported as a literal "{{ ... }}" ref
        assert all("{{" not in name for name, _tag in images)


def test_ignores_digest_pinned_and_templated_refs():
    with tempfile.TemporaryDirectory() as tmp:
        write(os.path.join(tmp, "mychart", "Chart.yaml"), "name: mychart\n")
        write(
            os.path.join(tmp, "mychart", "values.yaml"),
            """
image: myrepo/myapp@sha256:abcd1234
sidecar:
  image: "{{ .Values.sidecarImage }}"
""",
        )

        images = find_helm_chart_images(tmp)
        assert images == []


def test_registry_hostname_with_port_is_not_mistaken_for_tag():
    with tempfile.TemporaryDirectory() as tmp:
        write(os.path.join(tmp, "mychart", "Chart.yaml"), "name: mychart\n")
        write(
            os.path.join(tmp, "mychart", "values.yaml"),
            "image: myregistry.internal:5000/myapp:1.0\n",
        )

        images = find_helm_chart_images(tmp)
        assert images == [("myregistry.internal:5000/myapp", "1.0")]


def test_no_chart_yaml_means_nothing_found():
    with tempfile.TemporaryDirectory() as tmp:
        write(os.path.join(tmp, "notachart", "values.yaml"), "image: foo/bar:1.0\n")

        images = find_helm_chart_images(tmp)
        assert images == []
