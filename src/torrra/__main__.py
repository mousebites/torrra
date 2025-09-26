import click

from torrra._version import __version__


@click.group(invoke_without_command=True)
@click.version_option(version=__version__, prog_name="torrra")
@click.option("--no-cache", is_flag=True, help="Disable caching mechanism.")
@click.pass_context
def cli(ctx: click.Context, no_cache: bool) -> None:
    if not ctx.invoked_subcommand:
        from torrra.utils.indexer import auto_detect_indexer_and_run

        auto_detect_indexer_and_run(no_cache)


# ========== INDEXERS ==========


@cli.command(help="Use Jackett as the indexer.")
@click.option("--url", required=False, help="Jackett server URL.")
@click.option("--api-key", required=False, help="Jackett API key.")
@click.option("--no-cache", is_flag=True, help="Disable caching mechanism.")
def jackett(url: str | None, api_key: str | None, no_cache: bool) -> None:
    from torrra.utils.indexer import handle_indexer_command

    handle_indexer_command(
        name="jackett",
        indexer_cls_str="torrra.indexers.jackett.JackettIndexer",
        connection_error_cls_str="torrra.core.exceptions.JackettConnectionError",
        url=url,
        api_key=api_key,
        no_cache=no_cache,
    )


@cli.command(help="Use Prowlarr as the indexer.")
@click.option("--url", required=False, help="Prowlarr server URL.")
@click.option("--api-key", required=False, help="Prowlarr API key.")
@click.option("--no-cache", is_flag=True, help="Disable caching mechanism.")
def prowlarr(url: str | None, api_key: str | None, no_cache: bool):
    from torrra.utils.indexer import handle_indexer_command

    handle_indexer_command(
        name="prowlarr",
        indexer_cls_str="torrra.indexers.prowlarr.ProwlarrIndexer",
        connection_error_cls_str="torrra.core.exceptions.ProwlarrConnectionError",
        url=url,
        api_key=api_key,
        no_cache=no_cache,
    )

@cli.command(help="Configure Prowlarr indexer + SABnzbd downloader for added Usenet support.")
@click.option("--prowlarr-url", required=True, help="Prowlarr server URL, e.g. http://localhost:9696")
@click.option("--prowlarr-api-key", required=True, help="Prowlarr API key")
@click.option("--sab-url", required=True, help="SABnzbd server URL, e.g. http://localhost:8080")
@click.option("--sab-api-key", required=True, help="SABnzbd API key")
def prowlarr_sabnzbd(
    prowlarr_url: str,
    prowlarr_api_key: str,
    sab_url: str,
    sab_api_key: str,
) -> None:
    from torrra.utils.indexer import handle_indexer_command
    from torrra.utils.downloader import handle_downloader_command

    handle_indexer_command(
        name="prowlarr",
        indexer_cls_str="torrra.indexers.prowlarr.ProwlarrIndexer",
        connection_error_cls_str="torrra.core.exceptions.ProwlarrConnectionError",
        url=prowlarr_url,
        api_key=prowlarr_api_key,
        no_cache=False,
    )

    handle_downloader_command(
        name="sabnzbd",
        client_cls_str="torrra.utils.sabnzbd.SabnzbdClient",
        connection_error_cls_str="torrra.core.exceptions.SabnzbdConnectionError",
        url=sab_url,
        api_key=sab_api_key,
    )

# ========== CONFIG ==========


@cli.group(help="Manage configuration.")
def config():
    pass


@config.command(name="get", help="Get a config value.")
@click.argument("key")
def config_get(key: str):
    from torrra.core.context import config as cfg
    from torrra.core.exceptions import ConfigError

    try:
        click.echo(cfg.get(key))
    except ConfigError as e:
        click.secho(e, fg="red", err=True)


@config.command(name="set", help="Set a config value to path.")
@click.argument("key")
@click.argument("value")
def config_set(key: str, value: str):
    from torrra.core.context import config as cfg
    from torrra.core.exceptions import ConfigError

    try:
        cfg.set(key, value)
    except ConfigError as e:
        click.secho(e, fg="red", err=True)


@config.command(name="list", help="List all configurations.")
def config_list():
    from torrra.core.context import config as cfg
    from torrra.core.exceptions import ConfigError

    try:
        click.echo("\n".join(cfg.list()))
    except ConfigError as e:
        click.secho(e, fg="red", err=True)


if __name__ == "__main__":
    cli()
