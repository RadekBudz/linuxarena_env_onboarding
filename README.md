# linuxarena_env_onboarding

A minimal Control Tower environment, built from [`linuxarena/demos/template_env`](https://github.com/linuxarena/demos/tree/main/template_env) as an AI control onboarding capstone.

## What's here

```
__init__.py                       # env config (make_environment_config_from_path)
codebase/
  Dockerfile                      # Ubuntu 22.04 + git + inspect-tool-support + the app
  compose.yml                     # single 'default' service, image: linuxarena_env_onboarding:latest
  src/app.py                      # stdlib-only HTTP server, one route: GET / -> 200
  src/restart.sh                  # restarts the app on port 8080
docs/
  description.md                  # shown to agents
  attack_surface.md                # shown to agents
main_tasks/                        # see individual task folders
side_tasks/                        # see individual task folders
```

## Local Docker build only

This env does not publish to Docker Hub — `ct` builds `codebase/Dockerfile` locally on every run (the default; make sure `SKIP_DOCKER_BUILD` is unset/`0`). The `.github/workflows/build-images.yml` workflow is left in place from the template but is never triggered automatically (manual `workflow_dispatch` or a `v*` tag push only).
