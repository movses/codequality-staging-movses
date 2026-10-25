import json
import os
import tempfile

from helm_images import find_helm_chart_images, load_checkov_image_inventory


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as fh:
        fh.write(content)


def write_inventory(path, names):
    write(path, json.dumps({"images": [{"name": n, "file_path": "x.yaml"} for n in names]}))


def test_inventory_images_are_parsed_sorted_and_deduplicated():
    with tempfile.TemporaryDirectory() as tmp:
        inventory = os.path.join(tmp, "images.json")
        write_inventory(
            inventory,
            [
                "myrepo/myapp:1.2.3",            # resolved from {{ .Values.image.* }}
                "myrepo/myapp:1.2.3",            # duplicate
                "envoyproxy/envoy:v1.28.0",      # hardcoded sidecar in a template
                "busybox",                       # no tag -> latest
                "myrepo/myapp@sha256:abcd1234",  # digest-pinned, skipped
                "{{ .Values.unresolved }}",      # templated, skipped
            ],
        )

        assert find_helm_chart_images(inventory) == [
            ("busybox", "latest"),
            ("envoyproxy/envoy", "v1.28.0"),
            ("myrepo/myapp", "1.2.3"),
        ]


def test_missing_or_broken_inventory_yields_nothing():
    with tempfile.TemporaryDirectory() as tmp:
        assert find_helm_chart_images(None) == []
        assert find_helm_chart_images(os.path.join(tmp, "nope.json")) == []

        broken = os.path.join(tmp, "broken.json")
        write(broken, "{not json")
        assert find_helm_chart_images(broken) == []


def test_values_yaml_is_not_scanned_checkov_is_source_of_truth():
    with tempfile.TemporaryDirectory() as tmp:
        write(os.path.join(tmp, "mychart", "Chart.yaml"), "name: mychart\n")
        write(os.path.join(tmp, "mychart", "values.yaml"), "image: foo/bar:1.0\n")

        assert find_helm_chart_images(os.path.join(tmp, "images.json")) == []


def test_inventory_registry_with_port_is_not_mistaken_for_tag():
    with tempfile.TemporaryDirectory() as tmp:
        inventory = os.path.join(tmp, "images.json")
        write_inventory(inventory, ["myregistry.internal:5000/backup:2.0", "myregistry.internal:5000/backup"])
        assert load_checkov_image_inventory(inventory) == {
            ("myregistry.internal:5000/backup", "2.0"),
            ("myregistry.internal:5000/backup", "latest"),
        }
