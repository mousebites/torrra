# src/torrra/utils/downloader.py
from __future__ import annotations

import asyncio
import click

from typing import Any

from torrra.utils.helpers import lazy_import


def handle_downloader_command(
    name: str,
    client_cls_str: str,
    connection_error_cls_str: str,
    url: str | None,
    api_key: str | None,
) -> None:
    """
    Generic handler for downloader CLI commands (SABnzbd, NZBGet, etc).

    This function validates connectivity to the downloader service,
    persists configuration under ``downloaders.{name}``, and provides
    clear feedback to the user.

    Args:
        name: Identifier for the downloader (e.g. "sabnzbd").
        client_cls_str: Import path of the downloader client class.
        connection_error_cls_str: Import path of the associated connection error exception.
        url: Downloader server URL (must include scheme and port).
        api_key: Downloader API key for authentication.

    Example:
        >>> handle_downloader_command(
        ...     name="sabnzbd",
        ...     client_cls_str="torrra.utils.sabnzbd.SabnzbdClient",
        ...     connection_error_cls_str="torrra.core.exceptions.SabnzbdConnectionError",
        ...     url="http://localhost:8080",
        ...     api_key="abc123",
        ... )
    """
    if url is None or api_key is None:
        click.secho(
            "both --url and --api-key must be provided for downloader configuration.",
            fg="red",
            err=True,
        )
        return

    click.secho(f"connecting to {name} server at {url}", fg="cyan")

    client_cls = lazy_import(client_cls_str)
    connection_error_cls = lazy_import(connection_error_cls_str)

    async def validate_downloader() -> bool:
        try:
            client: Any = client_cls(base_url=url, api_key=api_key)
            # Simple connectivity check: call queue()
            await client.queue()
            return True
        except connection_error_cls as e:
            click.secho(str(e), fg="red", err=True)
            return False
        except Exception as e:
            click.secho(f"unexpected error while connecting to {name}: {e}", fg="red", err=True)
            return False

    if asyncio.run(validate_downloader()):
        from torrra.core.context import config

        # Persist downloader configuration
        config.set(f"downloaders.{name}.url", url)
        config.set(f"downloaders.{name}.api_key", api_key)

        click.secho(f"{name} configured successfully.", fg="green")
# src/torrra/utils/downloader.py
from __future__ import annotations

import asyncio
import click

from typing import Any

from torrra.utils.helpers import lazy_import


def handle_downloader_command(
    name: str,
    client_cls_str: str,
    connection_error_cls_str: str,
    url: str | None,
    api_key: str | None,
) -> None:
    """
    Generic handler for downloader CLI commands (SABnzbd, NZBGet, etc).

    This function validates connectivity to the downloader service,
    persists configuration under ``downloaders.{name}``, and provides
    clear feedback to the user.

    Args:
        name: Identifier for the downloader (e.g. "sabnzbd").
        client_cls_str: Import path of the downloader client class.
        connection_error_cls_str: Import path of the associated connection error exception.
        url: Downloader server URL (must include scheme and port).
        api_key: Downloader API key for authentication.

    Example:
        >>> handle_downloader_command(
        ...     name="sabnzbd",
        ...     client_cls_str="torrra.utils.sabnzbd.SabnzbdClient",
        ...     connection_error_cls_str="torrra.core.exceptions.SabnzbdConnectionError",
        ...     url="http://localhost:8080",
        ...     api_key="abc123",
        ... )
    """
    if url is None or api_key is None:
        click.secho(
            "both --url and --api-key must be provided for downloader configuration.",
            fg="red",
            err=True,
        )
        return

    click.secho(f"connecting to {name} server at {url}", fg="cyan")

    client_cls = lazy_import(client_cls_str)
    connection_error_cls = lazy_import(connection_error_cls_str)

    async def validate_downloader() -> bool:
        try:
            client: Any = client_cls(base_url=url, api_key=api_key)
            # Simple connectivity check: call queue()
            await client.queue()
            return True
        except connection_error_cls as e:
            click.secho(str(e), fg="red", err=True)
            return False
        except Exception as e:
            click.secho(f"unexpected error while connecting to {name}: {e}", fg="red", err=True)
            return False

    if asyncio.run(validate_downloader()):
        from torrra.core.context import config

        # Persist downloader configuration
        config.set(f"downloaders.{name}.url", url)
        config.set(f"downloaders.{name}.api_key", api_key)

        click.secho(f"{name} configured successfully.", fg="green")
