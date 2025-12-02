#!/usr/bin/env python3
"""Generate a static HTML report for the toy demo.

Writes `out/demo_report.html` with keys, signature, verification result,
and short explanatory text. No extra dependencies required.
"""
import os
import sys
import html
from datetime import datetime

# When this script is executed directly, Python's import path contains the
# script's directory (scripts/). Ensure project root is on sys.path so the
# `falcon_concept` package can be imported.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from falcon_concept import demo


def render_section(title, body_html):
    return f"""
    <section>
      <h2>{html.escape(title)}</h2>
      {body_html}
    </section>
    """


def prepare_html(context: dict) -> str:
    css = """
    body { font-family: Arial, sans-serif; max-width: 900px; margin: 24px auto; }
    pre { background: #f6f8fa; padding: 12px; overflow: auto; }
    .meta { color: #555; }
    button.copy { margin-left: 8px; }
    """

    js = """
    function copyText(id) {
      const t = document.getElementById(id).innerText;
      navigator.clipboard.writeText(t).then(()=>{
        alert('Copied to clipboard');
      }).catch(()=>{ alert('Copy failed'); });
    }
    """

    parts = []
    parts.append("<html><head><meta charset=\"utf-8\"><title>Falcon-concept Demo Report</title>")
    parts.append(f"<style>{css}</style>")
    parts.append(f"<script>{js}</script>")
    parts.append("</head><body>")
    parts.append(f"<h1>falcon-concept — Demo Report</h1>")
    parts.append(f"<div class=\"meta\">Generated: {html.escape(context['generated'])}</div>")

    # Parameters
    parts.append(render_section('Parameters', f"<pre>q = {context['q']}\nn = {context['n']}</pre>"))

    # Keys
    pk_html = f"<pre id=pub_t>{html.escape(repr(context['public_t']))}</pre>"
    pk_html += "<button class='copy' onclick=\"copyText('pub_t')\">Copy public t</button>"
    parts.append(render_section('Public Key (t)', pk_html))

    sk_html = f"<pre id=secret_s>{html.escape(repr(context['secret_s']))}</pre>"
    sk_html += "<button class='copy' onclick=\"copyText('secret_s')\">Copy secret s</button>"
    parts.append(render_section('Secret Key (s)', sk_html))

    # Signature
    sig_html = f"<pre id=sig_z>z = {html.escape(repr(context['sig']['z']))}\nc = {html.escape(repr(context['sig']['c']))}</pre>"
    sig_html += "<button class='copy' onclick=\"copyText('sig_z')\">Copy signature</button>"
    parts.append(render_section('Signature', sig_html))

    # Verification
    verified = 'Yes' if context['verified'] else 'No'
    up_html = f"<pre>{html.escape(repr(context['u_prime']))}</pre>"
    ver_html = f"<p><strong>Valid:</strong> {verified}</p>" + up_html
    parts.append(render_section('Verification', ver_html))

    # Explanation
    expl = """
    <p>This is a tiny pedagogical example showing the flow of a lattice-style
    signature scheme. It is intentionally insecure and uses tiny parameters.
    Do not use this for real cryptography.</p>
    """
    parts.append(render_section('Notes', expl))

    parts.append("</body></html>")
    return '\n'.join(parts)


def generate_report(out_path: str, message: bytes = b"BST"):
    (A, t), s = demo.keygen()
    sig = demo.sign(message, s, A)
    ok, u_prime = demo.verify(message, sig, A, t)

    context = {
        'generated': datetime.utcnow().isoformat() + 'Z',
        'q': demo.q,
        'n': demo.n,
        'public_t': t,
        'secret_s': s,
        'sig': sig,
        'verified': ok,
        'u_prime': u_prime,
    }

    html_content = prepare_html(context)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

    print(f"Wrote HTML report: {out_path}")


if __name__ == '__main__':
    out = os.path.join('out', 'demo_report.html')
    generate_report(out)
