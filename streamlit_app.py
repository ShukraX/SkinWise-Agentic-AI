"""Entry point for Streamlit Community Cloud. Runs app.py on every rerun."""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).parent / "app.py"), run_name="__main__")
