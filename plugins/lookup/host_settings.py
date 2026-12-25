from __future__ import annotations

import json
import sys
from pathlib import Path

from ansible.errors import AnsibleError
from ansible.plugins.lookup import LookupBase

DOCUMENTATION = """
name: host_settings
author: Dima S. <git@vorbster.guru>
short_description: Resolved base settings for one inventory host
description:
  - Load the infra tree and return the merged app settings for the current host.
options:
  _terms:
    description: Absolute path of the infra repository root.
    required: true
"""


class LookupModule(LookupBase):
    def run(self, terms, variables=None, **kwargs):
        if len(terms) != 1:
            raise AnsibleError("host_settings expects the repository root")
        root = Path(str(terms[0])).resolve()
        root_text = str(root)
        if root_text not in sys.path:
            sys.path.insert(0, root_text)
        try:
            from compiler.load import InventoryError, host_settings, load_inventory
        except ImportError as exc:
            raise AnsibleError(f"cannot import the compiler from {root}") from exc
        try:
            inventory = load_inventory(root)
        except InventoryError as exc:
            raise AnsibleError("inventory failed validation:\n" + "\n".join(exc.errors)) from exc
        hostname = (variables or {}).get("inventory_hostname")
        if not hostname:
            raise AnsibleError("host_settings needs inventory_hostname")
        try:
            settings = host_settings(inventory, hostname)
        except KeyError:
            raise AnsibleError(
                f"{hostname} is not a device or virtual machine in inventory/"
            ) from None
        return [json.dumps(settings)]
