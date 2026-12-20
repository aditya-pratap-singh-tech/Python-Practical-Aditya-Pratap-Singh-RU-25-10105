# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 4
# Question Number: 4.2

"""Structured Data ETL Pipeline: CSV to JSON, XML, and styled HTML report."""

import csv
import html
import json
from pathlib import Path
import xml.etree.ElementTree as ET


BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "records.csv"
JSON_PATH = BASE_DIR / "cleaned_records.json"
XML_PATH = BASE_DIR / "cleaned_records.xml"
HTML_PATH = BASE_DIR / "report.html"

SAMPLE_RECORDS = [
    ["101", "Aarav Mehta", "CSE", "88.5", "Pass"],
    ["102", "Diya Nair", "AI-DS", "92.0", "Pass"],
    ["103", "Rohan Kulkarni", "ECE", "64.0", "Pass"],
    ["104", "Sneha Verma", "CSE", "79.5", "Pass"],
    ["105", "Kabir Sharma", "IT", "48.0", "Fail"],
    ["106", "Ananya Iyer", "AI-DS", "95.0", "Pass"],
    ["107", "Vivaan Joshi", "ECE", "76.0", "Pass"],
    ["108", "Ishita Patel", "IT", "83.5", "Pass"],
    ["109", "Arjun Rao", "CSE", "71.0", "Pass"],
    ["110", "Meera Singh", "AI-DS", "86.0", "Pass"],
    ["111", "Devansh Gupta", "IT", "55.5", "Fail"],
    ["112", "Nandini Das", "ECE", "90.5", "Pass"],
]


def create_sample_csv(csv_path: Path) -> None:
    """Create a sample CSV file with 12 student performance records."""
    headers = ["ID", "Name", "Branch", "Score", "Status"]
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(SAMPLE_RECORDS)


def load_csv_records(csv_path: Path) -> list[dict[str, object]]:
    """Read and type-cast student records from CSV."""
    records: list[dict[str, object]] = []
    with csv_path.open("r", newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            records.append(
                {
                    "ID": int(row["ID"].strip()),
                    "Name": row["Name"].strip(),
                    "Branch": row["Branch"].strip(),
                    "Score": float(row["Score"].strip()),
                    "Status": row["Status"].strip(),
                }
            )
    return records


def compute_summary_statistics(records: list[dict[str, object]]) -> dict[str, object]:
    """Compute overall and branch-wise summary statistics (mean, min, max, count)."""
    scores = [float(r["Score"]) for r in records]
    branch_groups: dict[str, list[float]] = {}
    for rec in records:
        branch = str(rec["Branch"])
        branch_groups.setdefault(branch, []).append(float(rec["Score"]))

    group_stats: dict[str, dict[str, float | int]] = {}
    for branch, branch_scores in sorted(branch_groups.items()):
        group_stats[branch] = {
            "count": len(branch_scores),
            "mean": round(sum(branch_scores) / len(branch_scores), 2),
            "min": round(min(branch_scores), 2),
            "max": round(max(branch_scores), 2),
        }

    return {
        "total_records": len(records),
        "overall_mean": round(sum(scores) / len(scores), 2),
        "overall_min": round(min(scores), 2),
        "overall_max": round(max(scores), 2),
        "branch_summary": group_stats,
    }


def export_json(
    json_path: Path,
    threshold: float,
    stats: dict[str, object],
    filtered_records: list[dict[str, object]],
) -> None:
    """Export summary statistics and threshold-filtered records to formatted JSON."""
    payload = {
        "filter_threshold_score": threshold,
        "summary_statistics": stats,
        "filtered_count": len(filtered_records),
        "filtered_records": filtered_records,
    }
    with json_path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=4)


def export_xml(
    xml_path: Path,
    threshold: float,
    stats: dict[str, object],
    filtered_records: list[dict[str, object]],
) -> None:
    """Export summary statistics and filtered records to a structured XML file."""
    root = ET.Element("StudentETLReport", attrib={"threshold": str(threshold)})

    summary_el = ET.SubElement(root, "SummaryStatistics")
    ET.SubElement(summary_el, "TotalRecords").text = str(stats["total_records"])
    ET.SubElement(summary_el, "OverallMean").text = str(stats["overall_mean"])
    ET.SubElement(summary_el, "OverallMin").text = str(stats["overall_min"])
    ET.SubElement(summary_el, "OverallMax").text = str(stats["overall_max"])

    branches_el = ET.SubElement(summary_el, "BranchSummary")
    branch_map = stats["branch_summary"]
    assert isinstance(branch_map, dict)
    for branch, b_stats in branch_map.items():
        b_el = ET.SubElement(branches_el, "Branch", attrib={"name": branch})
        for key, value in b_stats.items():
            ET.SubElement(b_el, key.capitalize()).text = str(value)

    records_el = ET.SubElement(root, "FilteredRecords", attrib={"count": str(len(filtered_records))})
    for rec in filtered_records:
        rec_el = ET.SubElement(records_el, "Record", attrib={"id": str(rec["ID"])})
        ET.SubElement(rec_el, "Name").text = str(rec["Name"])
        ET.SubElement(rec_el, "Branch").text = str(rec["Branch"])
        ET.SubElement(rec_el, "Score").text = f"{float(rec['Score']):.2f}"
        ET.SubElement(rec_el, "Status").text = str(rec["Status"])

    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(xml_path, encoding="utf-8", xml_declaration=True)


def export_html(
    html_path: Path,
    threshold: float,
    stats: dict[str, object],
    filtered_records: list[dict[str, object]],
) -> None:
    """Export a styled HTML table report for summary statistics and filtered records."""
    branch_map = stats["branch_summary"]
    assert isinstance(branch_map, dict)

    branch_rows = "\n".join(
        f"<tr><td>{html.escape(branch)}</td><td>{b['count']}</td>"
        f"<td>{b['mean']:.2f}</td><td>{b['min']:.2f}</td><td>{b['max']:.2f}</td></tr>"
        for branch, b in branch_map.items()
    )

    record_rows = "\n".join(
        f"<tr><td>{rec['ID']}</td><td>{html.escape(str(rec['Name']))}</td>"
        f"<td>{html.escape(str(rec['Branch']))}</td><td>{float(rec['Score']):.2f}</td>"
        f"<td><span class='badge'>{html.escape(str(rec['Status']))}</span></td></tr>"
        for rec in filtered_records
    )

    document = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Structured Data ETL Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 32px; background: #f8fafc; color: #1e293b; }}
    h1, h2 {{ color: #0f172a; }}
    .meta {{ margin-bottom: 20px; color: #475569; }}
    table {{ width: 100%; border-collapse: collapse; margin-bottom: 28px; background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,0.08); }}
    th, td {{ padding: 10px 14px; border-bottom: 1px solid #e2e8f0; text-align: left; }}
    th {{ background: #1e3a8a; color: #ffffff; }}
    tr:hover {{ background: #f1f5f9; }}
    .badge {{ background: #dcfce7; color: #166534; padding: 3px 8px; border-radius: 12px; font-size: 0.85em; font-weight: bold; }}
  </style>
</head>
<body>
  <h1>Structured Data ETL Pipeline Report</h1>
  <p class="meta">
    Total Records: <strong>{stats['total_records']}</strong> |
    Overall Mean: <strong>{stats['overall_mean']}</strong> |
    Min/Max: <strong>{stats['overall_min']} / {stats['overall_max']}</strong> |
    Filter Threshold: <strong>Score &ge; {threshold}</strong>
  </p>

  <h2>Branch Summary Statistics</h2>
  <table>
    <thead>
      <tr><th>Branch</th><th>Count</th><th>Mean Score</th><th>Min Score</th><th>Max Score</th></tr>
    </thead>
    <tbody>
      {branch_rows}
    </tbody>
  </table>

  <h2>Filtered Records (Score &ge; {threshold})</h2>
  <table>
    <thead>
      <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
    </thead>
    <tbody>
      {record_rows}
    </tbody>
  </table>
</body>
</html>
"""
    html_path.write_text(document, encoding="utf-8")


def main() -> None:
    """Execute the CSV -> JSON, XML, and HTML ETL pipeline."""
    threshold = 75.0
    create_sample_csv(CSV_PATH)
    records = load_csv_records(CSV_PATH)
    stats = compute_summary_statistics(records)
    filtered_records = [rec for rec in records if float(rec["Score"]) >= threshold]

    export_json(JSON_PATH, threshold, stats, filtered_records)
    export_xml(XML_PATH, threshold, stats, filtered_records)
    export_html(HTML_PATH, threshold, stats, filtered_records)

    print("=== Structured Data ETL Pipeline Completed ===")
    print(f"Input CSV       : {CSV_PATH.name} ({len(records)} records)")
    print(f"Overall Stats   : Mean={stats['overall_mean']}, Min={stats['overall_min']}, Max={stats['overall_max']}")
    print("Branch Summary  :")
    for branch, b_stats in stats["branch_summary"].items():
        print(f"  - {branch:<6}: count={b_stats['count']}, mean={b_stats['mean']}, min={b_stats['min']}, max={b_stats['max']}")
    print(f"Filtered (>= {threshold}): {len(filtered_records)} records")
    print(f"Exported Outputs: {JSON_PATH.name}, {XML_PATH.name}, {HTML_PATH.name}")


if __name__ == "__main__":
    main()
