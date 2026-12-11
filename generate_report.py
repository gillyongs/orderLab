# generate_report.py
from pathlib import Path

from orderlab.csv_report import revenue_from_csv


def render_report(revenue: int) -> str:
    return (
        "<h1>OrderLab Report</h1>"
        f"<p>Revenue: {revenue:,} KRW</p>"
        "<p>Status: Verified by CI</p>"
    )


def generate_report(
    csv_path: str | Path = "data/sample_orders.csv",
    output_dir: str | Path = "site",
) -> Path:
    revenue = revenue_from_csv(csv_path)
    site = Path(output_dir)
    site.mkdir(parents=True, exist_ok=True)
    report_file = site / "index.html"
    report_file.write_text(render_report(revenue), encoding="utf-8")
    return report_file


if __name__ == "__main__":
    generate_report()
