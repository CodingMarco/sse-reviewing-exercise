import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps


def read_temperature(path: Path) -> np.ndarray:
    with Image.open(path) as image:
        if image.mode == "I" or image.mode.startswith("I;16"):
            return np.asarray(image, dtype=np.float64) / 257
        return np.asarray(image.convert("L"), dtype=np.float64)


def advance(temperature: np.ndarray, diffusion: float) -> np.ndarray:
    # Repeat edge values to impose zero heat flux.
    padded = np.pad(temperature, 1, mode="edge")
    neighbors = (
        padded[:-2, 1:-1] + padded[2:, 1:-1]
        + padded[1:-1, :-2] + padded[1:-1, 2:]
    )
    return temperature + diffusion * (neighbors - 4 * temperature)


def write_snapshot(temperature: np.ndarray, path: Path, colormap: str) -> None:
    pixels = np.clip(np.rint(temperature), 0, 255).astype(np.uint8)
    image = Image.fromarray(pixels)
    if colormap == "heat":
        image = ImageOps.colorize(image, "#160b39", "#fcffa4", mid="#dd513a")
    image.save(path)


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be a positive integer")
    return number


def diffusion_factor(value: str) -> float:
    number = float(value)
    if not 0 < number < 0.25:
        raise argparse.ArgumentTypeError("must be greater than 0 and less than 0.25")
    return number


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Simulate heat diffusion from a grayscale image.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument("input", type=Path, help="initial temperature image")
    parser.add_argument("output", type=Path, help="folder for the output PNGs")
    parser.add_argument("--steps", type=positive_int, default=100, help="total time steps")
    parser.add_argument(
        "--every", type=positive_int, default=10,
        help="steps between snapshots; the initial and final states are always saved",
    )
    parser.add_argument(
        "--diffusion", type=diffusion_factor, default=0.2,
        help="diffusion factor per step, in (0, 0.25)",
    )
    parser.add_argument(
        "--colormap", choices=("grayscale", "heat"), default="grayscale",
        help="snapshot palette",
    )
    args = parser.parse_args()

    try:
        temperature = read_temperature(args.input)
        args.output.mkdir(parents=True, exist_ok=True)
        for stale in args.output.glob("heat_[0-9]*.png"):
            stale.unlink()
        width = max(6, len(str(args.steps)))
        for step in range(args.steps + 1):
            if step % args.every == 0 or step == args.steps:
                path = args.output / f"heat_{step:0{width}d}.png"
                write_snapshot(temperature, path, args.colormap)
            if step < args.steps:
                temperature = advance(temperature, args.diffusion)
    except OSError as exc:
        parser.exit(1, f"{parser.prog}: {exc}\n")


if __name__ == "__main__":
    main()
