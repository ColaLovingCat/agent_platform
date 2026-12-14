"""Compare a rendered COS page with the bundled template in one browser."""

import argparse
import sys
from pathlib import Path

from playwright.sync_api import Error, sync_playwright


TEMPLATE = Path(__file__).resolve().parents[1] / "templates" / "index.html"
ROUTES = {"home": "", "module": "#3", "list": "#3-1-4", "create": "#3-1-8", "step": "#3-1-0", "admin": ""}
WIDTHS = (1440, 1150, 800, 390)

# Sample one visible representative of each role. Compare computed values, not CSS spelling.
BOX = "backgroundColor borderTop borderRadius padding boxShadow"
TEXT = "fontSize fontWeight color"
SHELL = {
    "page": ("body", "backgroundColor fontFamily fontSize color"),
    "stripe": ("body", "height backgroundImage"),
    "header": ("header", "display height padding gap backgroundColor borderBottom"),
    "brand": ("header strong", TEXT + " letterSpacing"),
    "search": ("header input[type=search]", BOX + " fontSize"),
    "language": ("#langBtn", BOX + " " + TEXT),
    "main": ("main", "display"),
    "nav": ("nav", "backgroundColor position padding overflowY width"),
}
CONTENT = {
    "article": ("article", "padding"),
    "title": ("article h1", TEXT + " margin letterSpacing"),
    "grid": ("#grid", "display gap columns"),
    "card": ("#grid > aside", BOX + " maxWidth"),
}
HEADING = ("#grid h2", TEXT + " padding borderBottom")
WORK = {"toolbar": (".work section", "display justifyContent flexWrap gap margin")}
TABLE = {
    "scroll": (".work .scroll", "overflowX"),
    "table": (".work table", "borderCollapse whiteSpace"),
    "column": (".work th", TEXT + " padding backgroundColor borderBottom"),
    "cell": (".work td", "padding borderBottom fontSize"),
    "badge": (".work .badge", BOX + " " + TEXT),
}
PRIMARY = (".work .primary", BOX + " " + TEXT)
FIELD = BOX + " width fontSize"
ADMIN_BAR = "display alignItems justifyContent flexWrap gap"
PROFILES = {
    "admin": {
        # The content sample has no sidebar. Its containing width differs from a full system.
        "article": ("article", "paddingTop paddingBottom"),
        "titlebar": (".admin-title", ADMIN_BAR + " marginBottom"),
        "tools": (".admin-title .tools", ADMIN_BAR),
        "toolbar": (".admin-controls", ADMIN_BAR + " margin flexDirection padding backgroundColor borderRadius"),
        "count": ("#count", TEXT),
        "filters": (".admin-controls .tools", ADMIN_BAR),
        "filter": (".admin-controls input[type=search]", BOX + " fontSize"),
        "columns": ("#columns", BOX),
        "scroll": (".admin-contents .scroll", "overflowX overflowY"),
        "column": (".admin-contents th", TEXT + " backgroundColor position top"),
        "sort": ("th button", TEXT),
        "key": ("tbody td.key", "position left color backgroundColor"),
        "even": ("tbody tr:nth-child(2) td.key", "backgroundColor"),
        "action": ("tbody td.action", "position right"),
        "actions": ("td .actions", "display gap justifyContent"),
        "actionIcon": ("td .actions button svg", "width height"),
    },
    "home": {
        "heading": HEADING,
        "icon": ("#grid h2 svg", "width height padding borderRadius"),
        "task": ("#grid aside button", TEXT + " padding lineHeight"),
    },
    "module": {"task": ("#grid aside button", TEXT + " padding lineHeight")},
    "list": {
        **WORK, **TABLE,
        "filter": (".work input[type=text]", FIELD),
        "action": (".work td button", TEXT + " padding"),
    },
    "create": {
        **WORK, "heading": HEADING, "primary": PRIMARY,
        "label": (".work label", "display margin gap"),
        "field": (".work input[type=text]", FIELD),
    },
    "step": {**WORK, **TABLE, "heading": HEADING, "primary": PRIMARY},
}

SAMPLE = """async specs => {
  await document.fonts.ready;
  await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
  const values = {};
  for (const [role, [selector, properties]] of Object.entries(specs)) {
    const marker = `[data-cos="${role}"]`;
    const custom = document.querySelector(marker);
    const el = [...document.querySelectorAll(custom ? marker : selector)]
      .find(node => node.getClientRects().length && getComputedStyle(node).visibility !== 'hidden');
    if (!el) {
      values[role] = null;
      continue;
    }
    const css = getComputedStyle(el, role === 'stripe' && !custom ? '::before' : null);
    values[role] = {};
    for (const key of properties.split(' ')) {
      values[role][key] = key === 'columns' ? css.gridTemplateColumns.split(' ').length : css[key];
    }
  }
  return {values, overflow: document.documentElement.scrollWidth > window.innerWidth};
}"""


def target_url(value):
    if value.startswith(("https://", "http://", "file://")):
        return value
    path, sep, fragment = value.partition("#")
    return Path(path).resolve(strict=True).as_uri() + sep + fragment


def differences(reference, target, specs):
    if target["overflow"]:
        yield "document: horizontal overflow"
    for role, (selector, _) in specs.items():
        expected = reference["values"][role]
        actual = target["values"][role]
        if expected is None:
            raise ValueError(f"Reference missing {role}: {selector}")
        if actual is None:
            yield f"missing {role}: {selector}"
            continue
        for key, value in expected.items():
            if actual[key] != value:
                yield f"{role}.{key}: expected {value!r}, got {actual[key]!r}"


def check(browser, profile, url, content_only):
    reference = browser.new_page()
    target = browser.new_page()
    errors = []
    target.on("pageerror", lambda error: errors.append(str(error)))
    template = TEMPLATE.with_name("admin.html") if profile == "admin" else TEMPLATE
    reference.goto(template.as_uri() + ROUTES[profile])
    target.goto(url)
    target.locator('#grid > aside, [data-cos="card"], .admin-contents').first.wait_for(timeout=10000)
    failed = False
    for width in WIDTHS:
        specs = {**CONTENT, **PROFILES[profile]}
        if profile not in ("home", "admin"):
            specs["crumb"] = ("#crumb", "display gap marginBottom color")
        if not content_only and profile != "admin":
            specs.update(SHELL)
            if width <= 800:
                specs["toggle"] = ("#toggle", "display fontSize minHeight")
            elif profile in ("list", "create", "step"):
                specs["switch"] = ("nav .switch", BOX + " color")
                specs["create"] = ("nav .create", BOX + " justifyContent")
            else:
                specs["group"] = ("nav summary", TEXT + " gap padding")
        for page in (reference, target):
            page.set_viewport_size({"width": width, "height": 900})
        expected = reference.evaluate(SAMPLE, specs)
        actual = target.evaluate(SAMPLE, specs)
        issues = list(differences(expected, actual, specs))
        print(f"{profile} {width}px: {len(issues)} difference(s)")
        for issue in issues:
            print("  " + issue)
        failed |= bool(issues)
    for error in errors:
        print("Page error:", error)
    return int(failed or bool(errors))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=ROUTES, help="admin checks the three content areas only")
    parser.add_argument("target", help="URL or local HTML file, optionally with #fragment")
    parser.add_argument("--channel", choices=["chrome", "msedge"], help="Use installed browser")
    parser.add_argument("--content-only", action="store_true", help="Skip global shell checks")
    args = parser.parse_args()
    try:
        url = target_url(args.target)
        with sync_playwright() as pw:
            browser = pw.chromium.launch(channel=args.channel)
            try:
                return check(browser, args.profile, url, args.content_only)
            finally:
                browser.close()
    except (Error, OSError, ValueError) as exc:
        print(f"Cannot complete comparison: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
