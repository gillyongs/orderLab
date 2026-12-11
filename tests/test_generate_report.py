from generate_report import generate_report, render_report


def test_render_report():
    html = render_report(35_000)
    assert "OrderLab Report" in html
    assert "35,000 KRW" in html
    assert "Verified by CI" in html


def test_generate_report_creates_html(sample_csv, tmp_path):
    output_dir = tmp_path / "site"
    report_file = generate_report(csv_path=sample_csv, output_dir=output_dir)

    assert report_file == output_dir / "index.html"
    assert report_file.exists()
    content = report_file.read_text(encoding="utf-8")
    assert "Revenue: 35,000 KRW" in content
    assert "Status: Verified by CI" in content
