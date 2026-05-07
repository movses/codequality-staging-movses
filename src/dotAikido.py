from logger import logger as LOG
import yaml


def get_excluded_paths_from_dot_aikido_file(zip_file):
    try:
        dot_aikido_yaml = zip_file.read('.aikido').decode('utf-8')
        excluded_paths = get_excluded_paths_from_dot_aikido_yaml(dot_aikido_yaml)
        return excluded_paths

    except KeyError:
        # .aikido file does not exist in the zip root
        LOG.info("No .aikido file found in the root of the zip archive.")
        return []

    except Exception as err:
        LOG.info(err)
        return []


def _normalize_exclude_paths(paths):
    """Keep only non-empty strings; YAML lists may contain null or other types."""
    normalized = []
    for p in paths:
        if not isinstance(p, str):
            continue
        s = p.strip()
        if s:
            normalized.append(s)
    return normalized


def get_excluded_paths_from_dot_aikido_yaml(dot_aikido_yaml):
    dot_aikido_content = yaml.safe_load(dot_aikido_yaml)
    excluded_paths = dot_aikido_content.get('exclude', {}).get('paths', [])

    if not excluded_paths:
        return []

    if not isinstance(excluded_paths, list):
        LOG.info(f"Excluded paths from .aikido is not a list: {excluded_paths}")
        return []

    normalized = _normalize_exclude_paths(excluded_paths)
    if not normalized:
        return []

    LOG.info(f"Detected .aikido file with excluded paths: {normalized}")

    return normalized
