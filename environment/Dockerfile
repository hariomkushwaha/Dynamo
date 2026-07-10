# python:3.11-slim-bookworm, pinned by digest for reproducibility.
# Re-verify/update this digest periodically:
#   docker pull python:3.11-slim-bookworm
#   docker inspect --format='{{index .RepoDigests 0}}' python:3.11-slim-bookworm
FROM python:3.11-slim-bookworm@sha256:8868a8ce46300fe1038a2a9eb3ff740db8866b0cb30bf124379f2d3605d037ab

RUN pip install --no-cache-dir --root-user-action=ignore pytest==8.3.3

WORKDIR /app

# Only the task INPUT is baked in. No solution code lives in this image.
COPY environment/access.log /app/access.log

CMD ["/bin/bash"]
