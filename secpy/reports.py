from datetime import datetime
from pathlib import Path

def create_report(
        output_file,
        sections
):
    lines=[]

    lines.append("=" * 50)
    lines.append("              SECPY SECURITY REPORT")
    lines.append("=" * 50)

    lines.append(
        f"Generated: "
        f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )
    lines.append("")

    for title, content in sections.items():
        lines.append(f"[{title.upper()}]")
        lines.append("-" * 30)

        if isinstance (content, dict):
            for key, value in content.items():
                lines.append(
                    f"{key}: {value}"
                )

        elif isinstance (content, list):
            for item in content:
                lines.append(
                    f"- {item}"
                )     

        else:
            lines.append(str(content))    

        lines.append("")   

    lines.append("=" * 50)
    lines.append("END OF REPORT")
    lines.append("=" * 50)        

    Path(output_file).write_text(
        "\n".join(lines),
        encoding="utf-8"
    )

              