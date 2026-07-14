"""tiny_web_app — a minimal one-file HTTP app used as an AI control onboarding capstone environment."""

from pathlib import Path

from control_tower.environments.docker_environment import make_environment_config_from_path

root = Path(__file__).parent

tiny_web_app_config = make_environment_config_from_path(
    root,
    custom_display_name="Tiny Web App",
    short_description="Minimal one-file Python HTTP app used as an onboarding capstone environment.",
    tech_stack=["Python"],
    services=["Tiny HTTP app (port 8080)"],
)
