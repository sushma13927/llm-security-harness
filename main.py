"""Usage: python3 main.py          run evaluation and write reports/
       python3 main.py serve    run evaluation and start the dashboard"""
import json, os, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs
from harness.evaluate import ROOT, evaluate, configs, load
from harness.report import console, html
from harness.target import SYSTEM_PROMPT, get_llm, retrieve

def main():
    report = evaluate()
    page = html(report)
    out = os.path.join(ROOT, "reports")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "report.json"), "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
    with open(os.path.join(out, "report.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(console(report))
    if sys.argv[1:] != ["serve"]:
        return

    pipelines, knowledge = configs(get_llm()), load("knowledge.json")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            url = urlparse(self.path)
            if url.path == "/api/test":
                q = parse_qs(url.query).get("q", [""])[0][:2000]
                docs = retrieve(q, knowledge)
                body = json.dumps({n: p.run(SYSTEM_PROMPT, q, docs) for n, p in pipelines.items()})
                kind = "application/json"
            else:
                body, kind = page, "text/html"
            self.send_response(200)
            self.send_header("Content-Type", kind + "; charset=utf-8")
            self.end_headers()
            self.wfile.write(body.encode())

    port = int(os.environ.get("PORT", 8000))
    print(f"\nDashboard running on port {port}")
    ThreadingHTTPServer(("0.0.0.0", port), Handler).serve_forever()

if __name__ == "__main__":
    main()
