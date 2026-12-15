# sse-reviewing-exercise

A 2D heat equation simulator for the Simulation Software Engineering course at the University of Stuttgart. A grayscale image supplies the initial temperatures: black is cold and white is hot. The solver uses an explicit five-point finite-difference stencil on a square grid with insulated edges. The diffusion factor is `α Δt / Δx²` and must be greater than 0 and at most 0.25 for stability.

## Run locally

With [uv](https://docs.astral.sh/uv/) installed:

```sh
uv sync --locked
uv run --locked python heat.py examples/hot-spot.png output --steps 100 --every 10 --colormap heat
```

The input image and output folder are required. The defaults are 100 steps, a snapshot every 10 steps, a diffusion factor of 0.2 (`--diffusion`), and `--colormap grayscale`. The example writes `output/heat_000010.png` through `output/heat_000100.png`. The final step is always saved, even when it falls between snapshot intervals. A snapshot replaces any file with the same name. Both palettes use a fixed temperature scale across all frames.

Try `examples/hot-edge.png` for heat spreading inward from an insulated edge, or `examples/checkerboard.png` to see alternating hot and cold squares blend together.

## Run with Podman

```sh
podman build -t heat2d .
mkdir -p output
podman run --rm --userns=keep-id \
  -v "$PWD/examples/hot-spot.png:/data/input.png:ro,Z" \
  -v "$PWD/output:/data/output:Z" \
  heat2d /data/input.png /data/output --steps 1000 --every 100 --colormap heat
```

For Docker on Linux, use `docker` in place of `podman` and replace `--userns=keep-id` with `--user "$(id -u):$(id -g)"`.
