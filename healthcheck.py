import sys
import urllib.error
import urllib.request


def main() -> int:
    try:
        with urllib.request.urlopen("http://localhost:80/health", timeout=3) as resp:
            if 200 == resp.status:
                return 0
            return 1
    except (urllib.error.URLError, TimeoutError, ValueError):
        return 1


if __name__ == "__main__":
    sys.exit(main())