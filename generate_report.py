# Entry script that should call the reporting logic from lib/report_generator.py

from lib.report_generator import generate_csv_report

def main():
    generate_csv_report()

if __name__ == "__main__":
    main()
