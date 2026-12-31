from pathlib import Path
import subprocess
import sys

PROJECT_ROOT = Path(__file__).resolve().parent
DB_PATH = PROJECT_ROOT / "data" / "db" / "bluestock_mf.db"
QUERY_SCRIPT = PROJECT_ROOT / "scripts" / "run_queries.py"

def main():
    print("=" * 55)
    print("BLUESTOCK MUTUAL FUND ANALYTICS PIPELINE")
    print("=" * 55)

    if not DB_PATH.exists():
        print("ERROR: Database not found.")
        print("Prepare the database before running the analysis.")
        sys.exit(1)

    if not QUERY_SCRIPT.exists():
        print("ERROR: SQL query script not found.")
        sys.exit(1)

    print("\nDatabase found.")
    print("Executing SQL analysis...\n")

    result = subprocess.run(
        [sys.executable, str(QUERY_SCRIPT)],
        cwd=PROJECT_ROOT
    )

    if result.returncode != 0:
        print("\nPipeline execution failed.")
        sys.exit(result.returncode)

    print("\nSQL analysis completed successfully.")
    print("To launch the dashboard, run:")
    print("streamlit run dashboard/app.py")

if __name__ == "__main__":
    main()
