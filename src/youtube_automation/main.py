import json
import click
from youtube_automation.content_generator import generate_video_metadata
from youtube_automation.youtube_client import upload_video
from youtube_automation.config import settings


@click.group()
def cli():
    """YouTube Automation CLI."""


@cli.command()
@click.argument("topic")
def generate(topic: str):
    """Generate a metadata draft for a video topic."""
    metadata = generate_video_metadata(topic)
    click.echo(json.dumps(metadata, indent=2))


@cli.command()
@click.option("--video-file", required=True, help="Path to the video file to upload.")
@click.option("--title", required=True, help="Video title.")
@click.option("--description", default="", help="Video description.")
@click.option("--tags", default="", help="Comma-separated tags.")
@click.option("--privacy", default="private", type=click.Choice(["private", "public", "unlisted"]), help="Privacy status for the upload.")
def upload(video_file: str, title: str, description: str, tags: str, privacy: str):
    """Upload a video to YouTube."""
    if not settings.is_complete:
        raise click.ClickException("YouTube and OpenAI settings must be configured in .env.")

    tags_list = [tag.strip() for tag in tags.split(",") if tag.strip()]
    response = upload_video(video_file, title, description, tags_list, privacy_status=privacy)
    click.echo(json.dumps(response, indent=2))


@cli.command()
def status():
    """Print the current environment settings."""
    click.echo("OpenAI API key configured: {}".format(bool(settings.openai_api_key)))
    click.echo("YouTube channel configured: {}".format(bool(settings.youtube_channel_id)))


if __name__ == "__main__":
    cli()
