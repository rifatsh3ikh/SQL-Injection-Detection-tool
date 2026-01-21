import argparse
from banner import show_banner
from detector import scan_url

def main():
    show_banner()

    parser = argparse.ArgumentParser(
        description="SQL Injection Detection Tool (Authorized Testing Only)"
    )

    parser.add_argument(
        "-u", "--url",
        required=True,
        help="Target URL with parameters"
    )

    args = parser.parse_args()
    scan_url(args.url)

if __name__ == "__main__":
    main()
