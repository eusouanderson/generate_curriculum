import argparse
import json
import sys
from pathlib import Path


try:
    import weasyprint
except ImportError:
    weasyprint = None

try:
    import pdfkit
except ImportError:
    pdfkit = None

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

try:
    from jinja2 import Environment, FileSystemLoader
except ImportError:
    Environment = None


def render_template(html_file, data_file=None):
    """Se data_file existir, renderiza usando Jinja2."""
    html_path = Path(html_file)
    if data_file and Environment:
        data = json.loads(Path(data_file).read_text(encoding="utf-8"))
        env = Environment(loader=FileSystemLoader(str(html_path.parent)))
        template = env.get_template(html_path.name)
        return template.render(data)
    else:
        return Path(html_file).read_text(encoding="utf-8")


def convert_with_weasyprint(html_content, output_pdf, base_url):
    if not weasyprint:
        raise RuntimeError("WeasyPrint não está instalado. Use: pip install weasyprint")
    weasyprint.HTML(string=html_content, base_url=base_url).write_pdf(output_pdf)


def convert_with_pdfkit(html_content, output_pdf):
    if not pdfkit:
        raise RuntimeError(
            "pdfkit não está instalado. Use: pip install pdfkit e instale wkhtmltopdf"
        )
    pdfkit.from_string(html_content, str(output_pdf))


def convert_with_playwright(html_content, output_pdf, base_url):
    if not sync_playwright:
        raise RuntimeError(
            "Playwright não está instalado. Use: pip install playwright && playwright install"
        )
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(html_content, base_url=base_url)
        page.pdf(path=str(output_pdf), format="A4")
        browser.close()


def main():
    parser = argparse.ArgumentParser(description="Gerador de Currículo: HTML → PDF")
    parser.add_argument("input_html", help="Arquivo HTML ou template Jinja2")
    parser.add_argument("output_pdf", help="Arquivo de saída PDF")
    parser.add_argument(
        "--backend",
        choices=["weasyprint", "pdfkit", "playwright"],
        default="weasyprint",
    )
    parser.add_argument(
        "--data", help="Arquivo JSON com dados para template (opcional)"
    )

    args = parser.parse_args()

    html_content = render_template(args.input_html, args.data)
    base_url = str(Path(args.input_html).parent.resolve())

    if args.backend == "weasyprint":
        convert_with_weasyprint(html_content, args.output_pdf, base_url)
    elif args.backend == "pdfkit":
        convert_with_pdfkit(html_content, args.output_pdf)
    elif args.backend == "playwright":
        convert_with_playwright(html_content, args.output_pdf, base_url)
    else:
        sys.exit("Backend inválido")

    print(f"PDF gerado com sucesso: {args.output_pdf}")


if __name__ == "__main__":
    main()
