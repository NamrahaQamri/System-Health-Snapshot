from pathlib import Path
from datetime import datetime
from html import escape


def generate_dashboard(results):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows = ""

    for result in results:
        name = escape(result["name"])
        status = escape(result["status"])

        rows += f"""
        <tr>
            <td>{name}</td>
            <td class="{status}">{status}</td>
            <td>{timestamp}</td>
        </tr>
        """

    html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="5">
    <title>PySentinel Status Dashboard</title>

    <style>
        body {{
            background: #0f172a;
            color: #e2e8f0;
            font-family: Arial, sans-serif;
            padding: 40px;
        }}

        h1 {{
            color: #38bdf8;
        }}

        table {{
            width: 100%;
            border-collapse: collapse;
            background: #1e293b;
        }}

        th, td {{
            padding: 15px;
            text-align: left;
            border-bottom: 1px solid #334155;
        }}

        th {{
            background: #334155;
        }}

        .OK {{
            color: #4ade80;
            font-weight: bold;
        }}

        .WARN {{
            color: #facc15;
            font-weight: bold;
        }}

        .FAIL {{
            color: #f87171;
            font-weight: bold;
        }}
    </style>
</head>

<body>
    <h1>PySentinel Status Dashboard</h1>
    <p>Automated Web Intelligence & System Monitor</p>
    <p>Last updated: {timestamp}</p>

    <table>
        <tr>
            <th>Check</th>
            <th>Status</th>
            <th>Last Checked</th>
        </tr>

        {rows}
    </table>

    <p>Page refreshes automatically every 5 seconds.</p>
</body>
</html>
"""

    path = Path(__file__).parent / "status.html"
    path.write_text(html, encoding="utf-8")