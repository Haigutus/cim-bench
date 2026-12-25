# CimPal needs Java 25. Its library is not on Maven Central, but the release of
# its command line has everything in one file, with its own Apache Jena
FROM docker.io/eclipse-temurin:25-jre

# Install ca-certificates and git (needed for uv)
RUN apt-get update && \
    apt-get install -y ca-certificates git && \
    rm -rf /var/lib/apt/lists/*

# Copy uv from official image (pinned - bump deliberately)
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

ADD --checksum=sha256:86c756f79bf4c52e55e7f29ed0236f3c4fb9337b434c2ef09b3943bbd5dfe105 \
    https://github.com/Ch-Ivanov/CimPal/releases/download/2026.10.30.3/CimPal-CLI.jar /app/lib/CimPal-CLI-2026.10.30.3.jar
RUN chmod 644 /app/lib/*.jar

# Install Python dependencies (wheel cache persists via cache mount)
WORKDIR /app
COPY tool-configs/cimpal/pyproject.toml .
RUN --mount=type=cache,target=/root/.cache/uv UV_LINK_MODE=copy uv sync

# Source (benchmarks/, parsers/) is volume-mounted at runtime
ENV PYTHONPATH="/benchmarks/parsers:${PYTHONPATH}"
ENV CLASSPATH="/app/lib/*"
ENV PATH="/app/.venv/bin:${PATH}"

WORKDIR /benchmarks

CMD ["python", "run_validation.py", "cimpal"]
