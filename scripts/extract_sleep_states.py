"""Export scored sleep states to a Pynapple IntervalSet."""

# Model: gpt-6.2-sol

import argparse
from pathlib import Path

import pynapple as nap
from scipy.io import loadmat


def extract_states(mat_path: Path) -> nap.IntervalSet:
    """Return the scored intervals with lowercase state labels."""
    data = loadmat(mat_path, variable_names=["SleepState"], simplify_cells=True)
    intervals = data["SleepState"]["ints"]

    epochs = sorted(
        (start, end, state)
        for state in ("wake", "nrem", "rem")
        for start, end in intervals[f"{state.upper()}state"].reshape(-1, 2).tolist()
    )

    # Include the last scored second and leave a microsecond between adjacent bins.
    return nap.IntervalSet(
        start=[start for start, _, _ in epochs],
        end=[end + 1 - 1e-6 for _, end, _ in epochs],
        metadata={"state": [state for _, _, state in epochs]},
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mat_path", type=Path, help="Input SleepState.states.mat file")
    parser.add_argument(
        "-o", "--output", type=Path, help="Output .npz path (default: current directory)"
    )
    args = parser.parse_args()

    output = args.output or Path(args.mat_path.name).with_suffix(".npz")
    extract_states(args.mat_path).save(output)


if __name__ == "__main__":
    main()
