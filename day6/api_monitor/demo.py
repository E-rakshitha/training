"""Console demo (no Streamlit needed).  Run with:  python demo.py [config.json]"""
import sys

from monitor import ConfigError, load_config, run_checks
from reporter import print_console_report, save_csv, setup_logging


def main():
    config_path = sys.argv[1] if len(sys.argv) > 1 else "config.json"
    setup_logging()
    try:
        config = load_config(config_path)
    except ConfigError as e:
        print(f"Configuration error: {e}")
        return 1

    print(f"Checking {len(config['endpoints'])} endpoints...")
    results = run_checks(config)
    print_console_report(results)
    path = save_csv(results)
    print(f"\nCSV report : {path}\nLog file   : logs/monitor.log")
    return 0


if __name__ == "__main__":
    sys.exit(main())
