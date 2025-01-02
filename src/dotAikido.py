from logger import logger as LOG
import yaml


def get_excluded_paths_from_dot_aikido_file(zip_file):
    try:
        dot_aikido_file_entry = find_dot_aikido_file(zip_file)

        if not dot_aikido_file_entry:
            return []

        dot_aikido_yaml = zip_file.read(dot_aikido_file_entry).decode('utf-8')
        excluded_paths = get_excluded_paths_from_dot_aikido_yaml(dot_aikido_yaml)
        return excluded_paths

    except Exception as err:
        LOG.info(err)
        return []


def find_dot_aikido_file(zip_file):
    zip_entries = zip_file.namelist()

    dot_aikido_file_entry = next((entry for entry in zip_entries if entry.endswith('.aikido')), None)

    if not dot_aikido_file_entry:
        return None

    return dot_aikido_file_entry


def get_excluded_paths_from_dot_aikido_yaml(dot_aikido_yaml):
    dot_aikido_content = yaml.safe_load(dot_aikido_yaml)
    excluded_paths = dot_aikido_content.get('exclude', {}).get('paths', [])

    if not excluded_paths:
        return []

    LOG.info(f"Detected .aikido file with excluded paths: {excluded_paths}")

    if not isinstance(excluded_paths, list):
        LOG.info(f"Excluded paths from .aikido is not a list: {excluded_paths}")
        return []

    return excluded_paths
