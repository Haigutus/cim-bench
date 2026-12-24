# Stage 1: Build pybind11 wrapper
FROM ubuntu:24.04 AS builder

# Copy uv for Python version management (pinned - bump deliberately)
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

# Install build dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    wget \
    libxml2-dev \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install Python 3.14 and pybind11 using uv
WORKDIR /tmp/build_env
RUN --mount=type=cache,target=/root/.cache/uv \
    UV_LINK_MODE=copy uv python install 3.14 && \
    uv venv --python 3.14 && \
    UV_LINK_MODE=copy uv pip install 'pybind11[global]==3.1.0'

# Add Python 3.14 venv to PATH
ENV PATH="/tmp/build_env/.venv/bin:${PATH}"

# Download and install libcimpp CGMES 2.4.15 Jan 2020 .deb package (kept for runtime stage)
WORKDIR /tmp
RUN wget https://github.com/sogno-platform/libcimpp/releases/download/release/v2.3.1/libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb && \
    echo "588a48b42e080fee5c870e8e0bc4ee7553e740f5d091da114b1f80f5bf684721  libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb" | sha256sum -c && \
    (dpkg -i libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb || apt-get install -f -y)

# Build pybind11 wrapper
COPY parsers/libcimpp_wrapper /build/wrapper
WORKDIR /build/wrapper
RUN mkdir build && cd build && \
    cmake .. -DCMAKE_BUILD_TYPE=Release && \
    make -j$(nproc)

# Stage 2: Runtime with Python
FROM ubuntu:24.04

# Copy uv for Python management (pinned - bump deliberately)
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /uvx /bin/

# Install runtime dependencies
RUN apt-get update && apt-get install -y \
    libxml2 \
    libstdc++6 \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Install libcimpp from the .deb already downloaded in the builder
COPY --from=builder /tmp/libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb /tmp/libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb
RUN dpkg -i /tmp/libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb && rm /tmp/libcimpp_CGMES_2.4.15_27JAN2020-2.3.1-Linux.deb

# Copy built wrapper from builder
COPY --from=builder /build/wrapper/build/_libcimpp_benchmark*.so /app/lib/

# Install Python dependencies (wheel cache persists via cache mount)
WORKDIR /app
COPY tool-configs/libcimpp/pyproject.toml .
RUN --mount=type=cache,target=/root/.cache/uv UV_LINK_MODE=copy uv sync

# Source (benchmarks/, parsers/) is volume-mounted at runtime
ENV LD_LIBRARY_PATH="/usr/local/lib:/app/lib:${LD_LIBRARY_PATH}"
ENV PYTHONPATH="/app/lib:/benchmarks/parsers:${PYTHONPATH}"
ENV PATH="/app/.venv/bin:${PATH}"

WORKDIR /benchmarks

CMD ["pytest", "docker_libcimpp_realgrid_benchmark.py", "--benchmark-only", \
     "--benchmark-json=/output/libcimpp_realgrid_benchmark.json"]
