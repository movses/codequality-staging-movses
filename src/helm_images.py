"""Collect docker image references from Helm charts / Kubernetes manifests.

Helm charts frequently hardcode sidecar/init-container images (eg. envoy,
istio-proxy, linkerd-proxy) that never show up in a Dockerfile, so our normal
base-image detection never saw them ("losing all docker images defined in
helm charts").

Source of truth: checkov. The checkov run in `run_checkov` already executes
`helm template` on every chart (and parses plain Kubernetes manifests /
Kustomize overlays) to build its Kubernetes graph. With `AIKIDO_IMAGES_OUTPUT=true`
(set under the `iac_output_images` feature flag) our checkov fork dumps the
container images found in that graph to `results_images.json`, so templated references like
`{{ .Values.image.repository }}:{{ .Values.image.tag }}` come back fully
resolved. We deliberately do not try to find images ourselves.
"""
import json
import os

from logger import logger as LOG


def _split_name_and_tag(image_ref):
    """Split a docker image reference into (name, tag).

    Only the last ':' that comes after the final '/' is treated as the tag
    separator, so a registry hostname with a port
    (eg. "myregistry.io:5000/app:1.0") is not mistaken for the tag.
    Returns None for templated (unresolved) or digest-pinned references.
    """
    if not image_ref or not isinstance(image_ref, str) or "{{" in image_ref:
        return None

    image_ref = image_ref.strip().strip("'\"")
    if not image_ref or "@" in image_ref:
        # digest-pinned (name@sha256:...) refs aren't a (name, tag) pair
        return None

    last_slash = image_ref.rfind("/")
    last_colon = image_ref.rfind(":")

    if last_colon > last_slash:
        name = image_ref[:last_colon]
        tag = image_ref[last_colon + 1:]
    else:
        name = image_ref
        tag = "latest"

    name = name.strip()
    tag = tag.strip() or "latest"

    if not name or "{{" in tag:
        return None

    return name, tag


def load_checkov_image_inventory(inventory_path):
    """Read the image inventory written by our checkov fork and return a set
    of (name, tag) pairs.

    File shape: {"images": [{"name": "envoyproxy/envoy:v1.28.0", "file_path": ..., ...}, ...]}
    A missing/unreadable file (eg. checkov crashed before writing) yields an
    empty set.
    """
    found = set()
    if not inventory_path or not os.path.isfile(inventory_path):
        return found

    try:
        with open(inventory_path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except Exception as e:
        LOG.warning("helm_images: could not read checkov image inventory %s: %s", inventory_path, e)
        return found

    for entry in (data or {}).get("images", []) or []:
        name = entry.get("name") if isinstance(entry, dict) else entry
        parsed = _split_name_and_tag(name)
        if parsed:
            found.add(parsed)

    return found


def find_helm_chart_images(checkov_inventory_path):
    """Return the unique, sorted (image_name, tag) pairs from checkov's image
    inventory."""
    return sorted(load_checkov_image_inventory(checkov_inventory_path))
