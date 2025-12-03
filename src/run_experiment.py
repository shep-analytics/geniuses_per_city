import os
import subprocess
import sys


ROOT_DIR = os.path.dirname(os.path.dirname(__file__))


def run_script(module: str) -> None:
    print(f"=== Running {module} ===")
    result = subprocess.run([sys.executable, "-m", f"src.{module}"], cwd=ROOT_DIR)
    if result.returncode != 0:
        raise SystemExit(f"{module} failed with exit code {result.returncode}")


def main() -> None:
    os.makedirs(os.path.join(ROOT_DIR, "data", "raw"), exist_ok=True)
    os.makedirs(os.path.join(ROOT_DIR, "data", "processed"), exist_ok=True)

    run_script("download_geniuses")
    run_script("download_city_populations")
    run_script("process_geniuses")
    run_script("process_city_populations")
    run_script("analyze_genius_density")


if __name__ == "__main__":
    main()

