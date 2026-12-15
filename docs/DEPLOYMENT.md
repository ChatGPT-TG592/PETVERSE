# Deployment

Target: YunoHost on Debian ARM64.

The production package must install an isolated Python environment, build and serve the frontend, create a dedicated system user, configure a systemd service, proxy API requests through NGINX, and implement backup, restore, upgrade, and removal scripts.

`my_webapp` may be used as a packaging reference, but it does not by itself provide the Python runtime or production service lifecycle required here.

Do not deploy the current scaffold as a public multi-user service: authentication and persistent owner isolation are not implemented yet.
