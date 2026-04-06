import os
import sys
import subprocess


def run_script(script_name: str) -> None:
    if not os.path.exists(script_name):
        print(f"❌ File not found: {script_name}")
        sys.exit(1)

    result = subprocess.run([sys.executable, script_name], capture_output=False)

    if result.returncode != 0:
        print(f"❌ Error while running {script_name}")
        sys.exit(1)

    print(f"✅ Finished {script_name}")


if __name__ == "__main__":
    print("🚀 Starting Behavioural Risk Scoring Project Pipeline...\n")

    run_script("data_generation.py")
    run_script("preprocessing.py")
    run_script("model_training.py")
    run_script("evaluation.py")

    print("\n✅ Project pipeline completed successfully!")

