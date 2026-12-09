
from playwright.sync_api import sync_playwright
from datetime import datetime

print("Starting Live Cricket Score Automation...")
print(f"Script started at: {datetime.now()}")

with sync_playwright() as p:

    print("Launching Chromium browser...")

    browser = p.chromium.launch(headless=False)

    page = browser.new_page(
        viewport={"width": 1920, "height": 1080}
    )

    print("Opening Cricbuzz website...")

    page.goto(
        "https://www.cricbuzz.com/",
        wait_until="domcontentloaded"
    )

    print("Waiting for cricket scores...")

    page.wait_for_selector(
        "body",
        state="visible",
        timeout=30000
    )

    page.wait_for_timeout(5000)

    # Extract complete website text
    cricket_score = page.locator("body").inner_text()

    # Display cricket score
    print("\n================================")
    print("       LIVE CRICKET SCORE")
    print("================================")

    print(cricket_score)

    print("================================")

    # Save website screenshot
    page.screenshot(
        path="score.png",
        full_page=True
    )

    print("Screenshot saved as score.png")

    # Save cricket report
    with open(
        "cricket_live_score.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write("LIVE CRICKET SCORE REPORT\n")

        file.write(f"Date: {datetime.now()}\n\n")

        file.write("Live Cricket Score\n")

        file.write(cricket_score)

    print("Report saved as cricket_live_score.txt")

    browser.close()

print("Automation finished!")
