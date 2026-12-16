# sse-reviewing-exercise

A 2D heat equation simulator for the Simulation Software Engineering course at the University of Stuttgart. A grayscale image supplies the initial temperatures: black is cold and white is hot. The solver uses an explicit five-point finite-difference stencil on a square grid with insulated edges. The diffusion factor is `α Δt / Δx²` and must be greater than 0 and less than 0.25 to damp pixel-scale patterns.

## Run locally

With [uv](https://docs.astral.sh/uv/) installed:

```sh
uv sync --locked
uv run --locked python heat.py examples/hot-spot.png output --steps 100 --every 10 --colormap heat
```

The input image and output folder are required. The defaults are 100 steps, a snapshot every 10 steps, a diffusion factor of 0.2 (`--diffusion`), and `--colormap grayscale`. The example writes the initial state to `output/heat_000000.png`, then saves every 10th step through `output/heat_000100.png`. The initial and final states are always saved, even if the final step falls between snapshot intervals. A snapshot replaces any file with the same name. Both palettes use a fixed temperature scale across all frames.

Try `examples/hot-edge.png` for heat spreading inward from an insulated edge, or `examples/checkerboard.png` to see alternating hot and cold squares blend together.

## Run in a container

```sh
./run-container.sh examples/hot-spot.png output --steps 1000 --every 100 --colormap heat
```

The script uses Podman if installed, otherwise Docker. It builds the image, creates the output folder, and runs the container with your user ID. Pass simulator options after the input image and output folder. Run `./run-container.sh --help` to see all simulator options.
