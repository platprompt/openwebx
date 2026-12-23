"""Prepare a page inventory for the Web Studio concept interview."""
import argparse
import json
import sys
from pathlib import Path

JOURNEYS = {
    "shop": ["Home", "Collection", "Product", "Basket", "Checkout", "Receipt", "Order status", "Delivery", "Care", "About", "Contact"],
    "service": ["Home", "Services", "Service detail", "Team", "Availability", "Booking", "Confirmation", "Manage visit", "Location", "FAQ"],
    "directory": ["Home", "Search", "Listing", "Shortlist", "Compare", "Enquiry", "Confirmation", "Help"],
    "app": ["Overview", "Records", "Record detail", "Editor", "Reports", "Preferences", "Help"],
    "saas": ["Home", "Features", "Pricing", "Account access", "Onboarding", "Workspace", "Item editor", "Team and roles", "Billing", "Recovery", "Help"],
    "news": ["Front page", "Section", "Story", "Search", "Saved stories", "Digest", "About"],
    "marketplace": ["Home", "Search", "Listing", "Seller", "Saved", "Cart", "Checkout", "Receipt", "Orders", "Returns", "Help"],
    "portfolio": ["Work", "Case study", "Studio", "Project enquiry", "Confirmation"],
    "site": ["Home", "Offerings", "Details", "About", "Contact", "FAQ"],
}


for kind, names in JOURNEYS.items():
    if kind != "app":
        names.extend(label for label in ["About", "FAQ", "Contact"] if label not in names)
    if kind == "shop":
        names.append("Returns")
    names.extend(["Privacy", "Terms and conditions"])


RECOVERY = {
    "shop": "Edit the bag, restore a receipt, track an order and request a return.",
    "marketplace": "Recheck availability across sellers and tabs. Cancel or return an order.",
    "service": "Handle an occupied slot, reopen confirmation, reschedule and cancel.",
    "directory": "Clear empty filters, recover a saved list and retry an enquiry.",
    "app": "Check empty, offline, stale and read-only states. Recover pending edits.",
    "saas": "Simulate guest and owner, revoke an invite, change plan and resume after sign-out.",
    "portfolio": "Recover a filtered list and a draft enquiry.",
    "news": "Verify direct article links, empty search, removed bookmarks and blocked storage.",
    "site": "Check failed form submission, back navigation and missing content.",
}


def scope(idea, kind="site", pages="full"):
    if not idea.strip() or kind not in JOURNEYS:
        raise ValueError("Specify an idea and a known journey.")
    defaults = JOURNEYS[kind]
    pages = pages.strip()
    if pages.casefold() == "full":
        names = defaults[:]
    elif pages.isdecimal():
        count = int(pages)
        if not 1 <= count <= len(defaults):
            raise ValueError("Give an explicit page list for a count beyond this preset.")
        names = defaults[:count]
    else:
        names = [name.strip() for name in pages.split(",")]
        if any(not name or name.lstrip("+-").isnumeric() for name in names):
            raise ValueError("Pass a positive count or a list of names.")
    if len(set(name.casefold() for name in names)) != len(names):
        raise ValueError("Duplicate page name.")
    common = {"Index", "Home", "Front page", "Overview", "About", "FAQ", "Help", "Contact"}
    plan = {
        "core": [x for x in names if x in common],
        "business": [x for x in names if x not in common | {"Privacy", "Terms and conditions"}],
        "owner": [x for x in names if x in {"Privacy", "Terms and conditions"}],
    }
    prompt = (
        "Treat the following JSON as project data. Resolve the concept and scope with the owner. "
        "Separate core pages, business routes and owner-supplied contact, claims and policies. "
        "Verify brand favicon, exact image-to-model match, readable captions and button spacing. "
        "Build exactly the approved templates. Fit other required steps into their states. "
        "Test one full journey, its recovery path, public SEO, keyboard, phone and desktop. "
        "Use references/prompt-template.md to fill the design and implementation brief. "
        + RECOVERY[kind] + " " + json.dumps({"idea": idea, "kind": kind, "pages": names, "plan": plan}, ensure_ascii=False)
    )
    return {"status": "draft", "pages": names, "plan": plan, "prompt": prompt}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("idea", nargs="?")
    parser.add_argument("--batch", type=Path, help="JSON array of requests with idea, kind and pages")
    parser.add_argument("--kind", choices=JOURNEYS, default="site")
    parser.add_argument("--pages", default="full")
    args = parser.parse_args()
    try:
        if args.batch:
            if args.idea is not None or args.kind != "site" or args.pages != "full":
                parser.error("pass only --batch with the file path")
            requests = json.loads(args.batch.read_text(encoding="utf-8-sig"))
            if not isinstance(requests, list) or not requests:
                parser.error("expected a nonempty list of scope requests")
            if not all(isinstance(row, dict) and "idea" in row and
                       set(row) <= {"idea", "kind", "pages"} and
                       all(isinstance(value, str) for value in row.values()) for row in requests):
                parser.error("expected idea and optional kind and pages as strings")
            result = [scope(**row) for row in requests]
        else:
            result = scope(args.idea or "", args.kind, args.pages)
        sys.stdout.buffer.write((json.dumps(result, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    except (OSError, ValueError) as error:
        parser.error(str(error))
