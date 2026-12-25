
#!/usr/bin/env python3
"""
SHIZULKO RECON
Passive Reconnaissance & Public Intelligence Tool
Authorized security research only.
"""

import argparse
import json
import socket
import ssl
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


VERSION = "1.0.0"
USER_AGENT = "SHIZULKO-RECON/1.0"


def resolve_dns(domain):
    """Resolve public DNS information."""
    try:
        results = socket.getaddrinfo(domain, None)
        return sorted({item[4][0] for item in results})
    except socket.gaierror:
        return []


def check_https(domain):
    """Inspect HTTPS certificate metadata."""
    try:
        context = ssl.create_default_context()
        with socket.create_connection((domain, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as secure:
                cert = secure.getpeercert()
                return {
                    "tls_version": secure.version(),
                    "subject": cert.get("subject", []),
                    "issuer": cert.get("issuer", []),
                    "expires": cert.get("notAfter"),
                }
    except (OSError, ssl.SSLError) as error:
        return {"error": str(error)}


def check_http(domain):
    """Retrieve basic HTTP response metadata."""
    url = f"https://{domain}"
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT}, method="HEAD"
    )

    try:
        with urllib.request.urlopen(request, timeout=8) as response:
            return {
                "status": response.status,
                "final_url": response.url,
                "server": response.headers.get("Server"),
                "content_type": response.headers.get("Content-Type"),
            }
    except Exception as error:
        return {"error": str(error)}


def main():
    parser = argparse.ArgumentParser(
        description="SHIZULKO RECON - Passive Security Research"
    )
    parser.add_argument("domain", help="Authorized domain to inspect")
    parser.add_argument(
        "--output",
        default="reports",
        help="Output directory (default: reports)"
    )
    args = parser.parse_args()

    domain = args.domain.strip().lower()

    if (
        not domain
        or "://" in domain
        or "/" in domain
        or " " in domain
    ):
        parser.error("Provide a domain name without URL paths or schemes.")

    print("=" * 55)
    print(" SHIZULKO RECON v" + VERSION)
    print(" PASSIVE RECONNAISSANCE")
    print("=" * 55)

    print("\n[1] DNS RESOLUTION")
    dns = resolve_dns(domain)
    print(dns if dns else "No DNS results")

    print("\n[2] HTTPS CERTIFICATE")
    certificate = check_https(domain)
    print(json.dumps(certificate, indent=2))

    print("\n[3] HTTP RESPONSE")
    http = check_http(domain)
    print(json.dumps(http, indent=2))

    report = {
        "tool": "SHIZULKO-RECON",
        "version": VERSION,
        "target": domain,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "dns": dns,
        "https": certificate,
        "http": http,
    }

    output_dir = Path(args.output)
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = output_dir / f"{domain.replace('.', '_')}_report.json"
    filename.write_text(
        json.dumps(report, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )

    print("\n[+] Report saved:", filename)
    print("[+] Research completed.")


if __name__ == "__main__":
    main()
