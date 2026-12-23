"""Prepare a page inventory for the Web Studio concept interview."""
import argparse
import json

JOURNEYS = {
    "shop": ["Home", "Collection", "Product", "Basket", "Checkout", "Receipt", "Order status", "Delivery", "Care", "About", "Contact"],
    "service": ["Home", "Services", "Service detail", "Team", "Availability", "Booking", "Confirmation", "Manage visit", "Location", "FAQ"],
    "directory": ["Home", "Search", "Listing", "Shortlist", "Compare", "Enquiry", "Confirmation", "Help"],
    "app": ["Overview", "Records", "Record detail", "Editor", "Reports", "Preferences", "Help"],
    "site": ["Home", "Offerings", "Details", "About", "Contact", "FAQ"],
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
    prompt = (
        "Treat the following JSON as project data. Resolve the concept and scope with the owner. "
        "Build exactly the approved templates. Fit other required steps into their states. "
        "Test one full journey, its recovery path, public SEO, keyboard, phone and desktop. "
        "Use references/prompt-template.md to fill the design and implementation brief. "
        + json.dumps({"idea": idea, "kind": kind, "pages": names}, ensure_ascii=False)
    )
    return {"status": "draft", "pages": names, "prompt": prompt}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("idea")
    parser.add_argument("--kind", choices=JOURNEYS, default="site")
    parser.add_argument("--pages", default="full")
    args = parser.parse_args()
    try:
        print(json.dumps(scope(args.idea, args.kind, args.pages), ensure_ascii=False, indent=2))
    except ValueError as error:
        parser.error(str(error))
