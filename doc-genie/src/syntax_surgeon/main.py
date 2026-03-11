"""Entry point for the Syntax Surgeon application."""

import argparse
import ast
import sys

from . import __version__

# optional flask import for preview server
try:
    from flask import Flask, render_template_string, request, jsonify
except ImportError:
    Flask = None  # flask may not be installed



def check_syntax(code: str) -> bool:
    try:
        ast.parse(code)
        return True
    except SyntaxError as err:
        print(f"SyntaxError: {err}")
        return False


def format_code(code: str) -> str:
    # run black or autopep8 through subprocess or API
    # placeholder implementation
    return code


# --- Flask preview server ---------------------------------------------------

def create_app() -> Flask:
    """Build a small Flask app for previewing Syntax Surgeon."""
    if Flask is None:
        raise RuntimeError("Flask is not installed; cannot start server")

    app = Flask(__name__)

    @app.route("/", methods=["GET"])
    def index():
        return render_template_string(
            """
            <!doctype html>
            <html lang="en">
            <head><title>Syntax Surgeon Preview</title></head>
            <body>
                <h1>Syntax Surgeon</h1>
                <p>This is a preview page. Use the CLI or POST to /analyze with your code.</p>
            </body>
            </html>
            """
        )

    @app.route("/analyze", methods=["POST"])
    def analyze():
        payload = request.get_json(force=True)
        code = payload.get("code", "")
        syntax_ok = check_syntax(code)
        formatted = format_code(code)
        return jsonify({"syntax_ok": syntax_ok, "formatted": formatted})

    return app


# --- CLI --------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Syntax Surgeon CLI")
    parser.add_argument("file", nargs="?", help="Python file to analyze")
    parser.add_argument("--check", action="store_true", help="Check syntax only")
    parser.add_argument("--format", action="store_true", help="Format the code")
    parser.add_argument("--serve", action="store_true", help="Start preview web server")
    parser.add_argument("--out", metavar="FILE", help="Write preview HTML to FILE (or '-' for stdout)")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args()

    if args.serve:
        app = create_app()
        app.run(host="127.0.0.1", port=5000, debug=True)
        return

    if args.out is not None:
        # render the same simple HTML and write it out
        html = """<!doctype html>\n<html lang=\"en\">\n<head><title>Syntax Surgeon Preview</title></head>\n<body>\n    <h1>Syntax Surgeon</h1>\n    <p>This is a preview page. Use the CLI or POST to /analyze with your code.</p>\n</body>\n</html>"""
        if args.out == "-":
            sys.stdout.write(html)
        else:
            try:
                with open(args.out, "w", encoding="utf-8") as f:
                    f.write(html)
                print(f"Wrote preview page to {args.out}")
            except IOError as e:
                print(f"Could not write to {args.out}: {e}")
                sys.exit(1)
        return

    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        except IOError as e:
            print(f"Could not read file: {e}")
            sys.exit(1)

        if args.check:
            ok = check_syntax(text)
            sys.exit(0 if ok else 1)

        if args.format:
            new = format_code(text)
            print(new)
            sys.exit(0)

        # fallback: print help
        parser.print_help()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
