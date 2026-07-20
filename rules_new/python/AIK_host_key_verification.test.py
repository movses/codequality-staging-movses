import paramiko
from paramiko import AutoAddPolicy, WarningPolicy, RejectPolicy, SSHClient
from paramiko import client
import asyncssh
import pysftp


def connect_auto_add_instance():
    ssh_client = paramiko.SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh_client.connect("example.com")


def connect_auto_add_class():
    ssh_client = SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(AutoAddPolicy)
    ssh_client.connect("example.com")


def connect_warning_policy():
    ssh_client = paramiko.SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(paramiko.WarningPolicy())
    ssh_client.connect("example.com")


def connect_warning_policy_imported():
    ssh_client = SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(WarningPolicy())
    ssh_client.connect("example.com")


def connect_via_client_module():
    ssh_client = client.SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(client.AutoAddPolicy())
    ssh_client.connect("example.com")


def connect_keyword_policy():
    ssh_client = SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(policy=AutoAddPolicy)
    ssh_client.connect("example.com")


def sftp_connect_example():
    client = paramiko.SSHClient()
    # ruleid: AIK_python_host_key_verification
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(hostname="sftp.example.com", port=22, username="user", password="pass")


def pysftp_disabled_hostkeys():
    cnopts = pysftp.CnOpts()
    # ruleid: AIK_python_host_key_verification
    cnopts.hostkeys = None
    with pysftp.Connection("host", username="me", password="pass", cnopts=cnopts):
        pass


async def asyncssh_disabled_known_hosts():
    # ruleid: AIK_python_host_key_verification
    async with asyncssh.connect("example.com", known_hosts=None) as conn:
        pass


def safe_reject_policy():
    ssh_client = paramiko.SSHClient()
    # ok: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(paramiko.RejectPolicy())
    ssh_client.connect("example.com")


def safe_reject_imported():
    ssh_client = SSHClient()
    # ok: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(RejectPolicy)
    ssh_client.connect("example.com")

def safe_default_policy():
    ssh_client = paramiko.SSHClient()
    # ok: AIK_python_host_key_verification
    ssh_client.connect("example.com")

def connect_policy_via_variable():
    policy = paramiko.AutoAddPolicy()
    ssh_client = paramiko.SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(policy)
    ssh_client.connect("example.com")


async def asyncssh_kwargs_unpacking():
    opts = {"known_hosts": None}
    # ruleid: AIK_python_host_key_verification
    async with asyncssh.connect("example.com", **opts) as conn:
        pass


class MyInsecurePolicy(paramiko.MissingHostKeyPolicy):
    def missing_host_key(self, client, hostname, key):
        pass 

def connect_custom_insecure_policy():
    ssh_client = paramiko.SSHClient()
    # ruleid: AIK_python_host_key_verification
    ssh_client.set_missing_host_key_policy(MyInsecurePolicy())
    ssh_client.connect("example.com")


def connect_client_keys_ignored_but_safe():
    ssh_client = paramiko.SSHClient()
    # ok: AIK_python_host_key_verification
    ssh_client.connect("example.com", look_for_keys=False)


def pysftp_falsy_bypass():
    cnopts = pysftp.CnOpts()
    # ruleid: AIK_python_host_key_verification
    cnopts.hostkeys = False
    with pysftp.Connection("host", username="me", password="pass", cnopts=cnopts):
        pass


def fabric_legacy_bypass():
    from fabric.api import env
    # ruleid: AIK_python_host_key_verification
    env.reject_unknown_hosts = False
    env.disable_known_hosts = True

