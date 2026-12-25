# vorbster.base

Base configuration for a host installed from the infra inventory. `base.yml` loads the host apps and version through the compiler in the `infra` submodule, or the sibling `infra` checkout when that submodule is absent. It runs one role per setting: hostname, timezone, repos, packages, update, sysctl, limits, access, sshd, services, and banner.

AAP installs this collection from `requirements.yml` before the job. The job template playbook is `base.yml`. Enable **Track submodules** and **Clean** on the project, then sync. Track submodules checks out the latest `infra` commit, which leaves the project directory modified. Clean discards that modification so the next sync can run.
