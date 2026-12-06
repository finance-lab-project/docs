"""Read the public handbook in signed-out Chrome sessions at desktop and phone widths."""

import json
import shutil
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen


def request(url, data=None, method=None):
    body = json.dumps(data).encode() if data is not None else None
    req = Request(url, data=body, method=method, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=20) as response:
        return json.load(response)["value"]


def wait_for(check, message, seconds=40):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        try:
            result = check()
            if result:
                return result
        except (OSError, URLError):
            pass
        time.sleep(0.25)
    raise AssertionError(message)


def exercise(driver, base, width, height):
    options = {"goog:chromeOptions": {"args": ["--headless=new", "--no-sandbox"]}}
    session = request(driver + "/session", {"capabilities": {"alwaysMatch": options}})["sessionId"]
    endpoint = driver + "/session/" + session

    def evaluate(script, *args):
        return request(endpoint + "/execute/sync", {"script": script, "args": list(args)})

    try:
        request(endpoint + "/window/rect", {"width": width, "height": height})
        # Chrome desktop has a minimum outer window width. Override the layout viewport for a real phone-width check.
        request(endpoint + "/goog/cdp/execute", {"cmd": "Emulation.setDeviceMetricsOverride",
                "params": {"width": width, "height": height, "deviceScaleFactor": 1, "mobile": width < 500}})
        request(endpoint + "/url", {"url": base})
        for path, heading in [("contribute", "Make your first contribution"),
                              ("engineering", "Engineering handbook"),
                              ("design", "Design and component index"),
                              ("roadmap", "Contribution roadmap"),
                              ("product-guide", "Try the monthly Budget")]:
            expected = urljoin(base, path + "/")
            clicked = evaluate("""
                const link = [...document.querySelectorAll('article a')].find(
                    a => new URL(a.href).pathname.replace(/\\/$/, '') === new URL(arguments[0]).pathname.replace(/\\/$/, ''));
                if (!link) return false;
                link.click();
                return true;
            """, expected)
            assert clicked, f"Missing home link to {path}"
            wait_for(lambda: evaluate("return document.querySelector('article h1')?.textContent") == heading,
                     f"Missing heading at {expected}")
            assert evaluate("return innerWidth") == width
            assert evaluate("return document.documentElement.scrollWidth <= innerWidth + 1"), f"Overflow in {path}"
            if path == "engineering":
                wait_for(lambda: evaluate("return document.querySelectorAll('article svg[aria-roledescription]').length >= 2"),
                         "Both architecture and agent diagrams must render")
            request(endpoint + "/url", {"url": base})
        print(f"Passed signed-out reader journey at {width} × {height}", flush=True)
    finally:
        request(endpoint, method="DELETE")


def main():
    if len(sys.argv) != 2 or not sys.argv[1].endswith("/"):
        raise SystemExit("Usage: check_handbook.py <handbook URL ending with slash>")
    driver = "http://127.0.0.1:9515"
    binary = shutil.which("chromedriver")
    if not binary:
        raise RuntimeError("Install Chrome and its matching chromedriver")
    with subprocess.Popen([binary, "--port=9515"], stdout=subprocess.DEVNULL) as process:
        try:
            wait_for(lambda: request(driver + "/status").get("ready"), "ChromeDriver did not start")
            for width, height in [(1440, 900), (390, 844)]:
                exercise(driver, sys.argv[1], width, height)
        finally:
            process.terminate()


if __name__ == "__main__":
    main()
