"""Spider Helm charts for docker image references.

Helm charts frequently hardcode sidecar/init-container images (eg. envoy,
istio-proxy, linkerd-proxy) directly in `values.yaml` or straight in a
rendered template, without those images ever showing up in a Dockerfile.
Our normal base-image detection only looks at Dockerfiles, so those images
were never reported to core and never got scanned ("losing all docker
images defined in helm charts").

This module is deliberately best-effort: we do not run `helm template` (no
guarantee helm/the right chart dependencies are available in the scanning
sandbox), we only look at literal strings already sitting in the chart:
  - `values.yaml` (and `values-<env>.yaml`), both the `image: "name:tag"`
    string shape and the `image: {repository: ..., tag: ...}` dict shape.
  - non-templated `image:` lines inside `templates/*.yaml`, since sidecar
    images are very often hardcoded there rather than wired through values.
"""
import os
import re

import yaml

from logger import logger as LOG

CHART_FILE_NAMES = ("Chart.yaml", "Chart.yml")
VALUES_FILE_PATTERN = re.compile(r"^values(-[\w.]+)?\.ya?ml$", re.IGNORECASE)

# Matches a literal "image: <value>" line. Lines containing "{{" are a Helm
# template expression, not a literal reference, and are skipped by
# _split_name_and_tag.
_TEMPLATE_IMAGE_LINE = re.compile(r"""^\s*image\s*:\s*['"]?([^\s'"#]+)['"]?\s*(?:#.*)?$""")


def find_chart_roots(working_dir):
    """Return every directory under working_dir that is a Helm chart root
    (ie. directly contains a Chart.yaml/Chart.yml)."""
    roots = []
    for root, _dirs, files in os.walk(working_dir):
        if any(name in files for name in CHART_FILE_NAMES):
            roots.append(root)
    return roots


def _split_name_and_tag(image_ref):
    """Split a docker image reference into (name, tag).

    Only the last ':' that comes after the final '/' is treated as the tag
    separator, so a registry hostname with a port
    (eg. "myregistry.io:5000/app:1.0") is not mistaken for the tag.
    Returns None for templated (unresolved) or digest-pinned references.
    """
    if not image_ref or "{{" in image_ref:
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


def _walk_values_for_images(node, found):
    """Recursively walk a parsed values.yaml document looking for image refs."""
    if isinstance(node, dict):
        image_node = node.get("image")
        if isinstance(image_node, str):
            parsed = _split_name_and_tag(image_node)
            if parsed:
                found.add(parsed)
        elif isinstance(image_node, dict):
            repository = image_node.get("repository") or image_node.get("repo")
            tag = image_node.get("tag", image_node.get("version", "latest"))
            registry = image_node.get("registry")
            if isinstance(repository, str) and repository.strip():
                name = repository.strip()
                if isinstance(registry, str) and registry.strip():
                    name = registry.strip().rstrip("/") + "/" + name
                tag_str = str(tag).strip() if tag is not None else "latest"
                if "{{" not in name and "{{" not in tag_str and "@" not in name:
                    found.add((name, tag_str or "latest"))

        for value in node.values():
            _walk_values_for_images(value, found)
    elif isinstance(node, list):
        for item in node:
            _walk_values_for_images(item, found)


def _scan_values_files(chart_root, found):
    for dirpath, _dirs, files in os.walk(chart_root):
        for file_name in files:
            if not VALUES_FILE_PATTERN.match(file_name):
                continue
            file_path = os.path.join(dirpath, file_name)
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as fh:
                    parsed = yaml.safe_load(fh)
            except Exception as e:
                LOG.debug("helm_images: could not parse %s as yaml: %s", file_path, e)
                continue
            _walk_values_for_images(parsed, found)


def _scan_template_files(chart_root, found):
    templates_dir = os.path.join(chart_root, "templates")
    if not os.path.isdir(templates_dir):
        return

    for dirpath, _dirs, files in os.walk(templates_dir):
        for file_name in files:
            if not file_name.endswith((".yaml", ".yml", ".tpl")):
                continue
            file_path = os.path.join(dirpath, file_name)
            try:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as fh:
                    for line in fh:
                        match = _TEMPLATE_IMAGE_LINE.match(line)
                        if not match:
                            continue
                        parsed = _split_name_and_tag(match.group(1))
                        if parsed:
                            found.add(parsed)
            except Exception as e:
                LOG.debug("helm_images: could not scan %s for images: %s", file_path, e)


def find_helm_chart_images(working_dir):
    """Spider every Helm chart under working_dir and return the unique,
    sorted (image_name, tag) pairs referenced by it."""
    found = set()

    for chart_root in find_chart_roots(working_dir):
        _scan_values_files(chart_root, found)
        _scan_template_files(chart_root, found)

    return sorted(found)
