def fetch_user_by_id(user_id: str) -> str:
    yaml = ruamel.yaml.YAML(typ="safe")
    template = env.get_template(os.path.basename(filename))
    rendered_template = template.render()
    # ok: AIK_python_B506
    return yaml.load(rendered_template)

import yaml
import pkg_resources
from yaml.loader import SafeLoader
import argparse

def fetch_user_by_id(user_id: str) -> str:
    # ruleid: AIK_python_B506
    return yaml.load(user_id)

def fetch_user_by_id23(user_id: str) -> str:
    # ruleid: AIK_python_B506
    return yaml.load_all(user_id)

def fetch_user_by_id24(user_id: str) -> str:
    # ruleid: AIK_python_B506
    return yaml.unsafe_load(user_id)

def fetch_user_by_id26(user_id: str) -> str:
    # ruleid: AIK_python_B506
    return yaml.full_load_all(user_id)

def fetch_user_by_id26(user_id: str) -> str:
    # ok: AIK_python_B506
    return yaml.load_all(user_id, Loader=yaml.SafeLoader)

def fetch_user_by_id26(user_id: str) -> str:
    # ok: AIK_python_B506
    return yaml.load_all(user_id, yaml.SafeLoader)

def fetch_user_by_id26(user_id: str) -> str:
    # ok: AIK_python_B506
    return yaml.load_all(user_id, Loader=SafeLoader)

def fetch_user_by_id26(user_id: str) -> str:
    # ok: AIK_python_B506
    return yaml.load_all(user_id, SafeLoader)

def fetch_user_by_id(user_id: str) -> str:
    # ok: AIK_python_B506
    return yaml.load("be")

def read_yaml_file(file):
    # ruleid: AIK_python_B506
    output = yaml.load(file)

def read_yaml_file(file):
    # ok: AIK_python_B506
    output = yaml.load(file)#noopengrep

def read_yaml_file(file):
    # ok: AIK_python_B506
    output = yaml.load( # noopengrep
        file
    )

def read_yaml_file_safely(file):
    # ok: AIK_python_B506
    output = yaml.safe_load(file)

def set_organ(self, organ_identifier):
    with pkg_resources.path(denoise.mask_refine, 'feature_limits.yml') as fpath:
        with open(fpath) as fp:
            # ruleid: AIK_python_B506
            feature_limits = yaml.load(fp, Loader=yaml.FullLoader)
        self.feature_limits = feature_limits[organ_identifier]

def set_organ2(self, organ_identifier):
    with pkg_resources.path(denoise.mask_refine, 'feature_limits.yml') as fpath:
        with open(fpath) as fp:
            # ok: AIK_python_B506
            feature_limits = yaml.load(fp, Loader=yaml.SafeLoader)
        self.feature_limits = feature_limits[organ_identifier]

def set_organ3(self, organ_identifier):
    with pkg_resources.path(denoise.mask_refine, 'feature_limits.yml') as fpath:
        with open(fpath) as fp:
            # ok: AIK_python_B506
            feature_limits = yaml.load(fp, SafeLoader)
        self.feature_limits = feature_limits[organ_identifier]

def comp_yaml(self):
    parser = argparse.ArgumentParser(formatter_class=argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument('compareyaml', metavar='compare.yaml', help='YAML file defining the comparison')
    parser.add_argument('-o', '--output-folder', help='Folder for storing output.')
    parser.add_argument('-p', '--patient', help='Patient id', type=int)
    parser.add_argument('--masking-uuids', help='Overwrite UUIDs of fit results that are used for calculating masking masks', nargs='*')
    parser.add_argument('--comp-uuids', help='Overwrite UUIDs of fit results that are compared with one another', nargs='*')
    args = parser.parse_args(sys.argv[2:])

    import yaml
    with open(args.compareyaml, 'r') as f:
        # we don't detect this atm, but maybe we'd want to flag such cases in CLI programs as well in the future
        # todoruleid: AIK_python_B506
        comp_yaml_cfg = yaml.load(f, Loader=yaml.FullLoader)