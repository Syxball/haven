#!/usr/bin/env python3
"""Regenerates the screenshots in docs/images/ from a headless Firefox.

One-time setup:
    brew install geckodriver
    pip3 install selenium

Usage:
    python3 scripts/screenshot.py

Seeds haven.html's localStorage with scripts/dummy-config.json (a generic
sample board — no real tiles/links) and captures the board in all three
themes, plus the Snippets shelf, Scratchpad and Settings panels, into
docs/images/. Re-run this after a UI change that should be reflected in
the docs.
"""
import json
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

ROOT = Path(__file__).resolve().parent.parent
HAVEN_HTML = ROOT / "haven.html"
IMAGES_DIR = ROOT / "docs" / "images"
DUMMY_CONFIG = Path(__file__).resolve().parent / "dummy-config.json"


def load_dummy_config() -> str:
    text = DUMMY_CONFIG.read_text()
    recent = int(time.time() * 1000) - 60_000  # 1 minute ago, stays inside todoHideMin
    text = text.replace('"RECENT_TIMESTAMP"', str(recent))
    json.loads(text)  # sanity check before injecting into the page
    return text


def main():
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    cfg_json = load_dummy_config()

    options = Options()
    options.add_argument("-headless")
    service = Service(executable_path="/opt/homebrew/bin/geckodriver")
    driver = webdriver.Firefox(service=service, options=options)
    driver.set_window_size(1300, 700)

    def shoot(name):
        out = str(IMAGES_DIR / f"{name}.png")
        try:
            driver.get_full_page_screenshot_as_file(out)
        except Exception:
            driver.save_screenshot(out)
        print("saved", out)

    try:
        url = f"file://{HAVEN_HTML}"
        driver.get(url)
        time.sleep(0.5)

        # Seed localStorage with the dummy config, then reload so load() picks it up.
        driver.execute_script(
            "localStorage.setItem('startpage.config.v1', arguments[0]);", cfg_json
        )
        driver.get(url)
        time.sleep(1)

        shoot("board-dark")

        driver.execute_script("document.documentElement.setAttribute('data-theme', 'light');")
        time.sleep(0.2)
        shoot("board-light")

        driver.execute_script("document.documentElement.setAttribute('data-theme', 'mocha');")
        time.sleep(0.2)
        shoot("board-mocha")

        driver.execute_script("document.documentElement.setAttribute('data-theme', 'dark');")
        time.sleep(0.2)

        driver.find_element(By.ID, "snippetBtn").click()
        time.sleep(0.3)
        shoot("snippets")
        driver.find_element(By.CSS_SELECTOR, "#snippetDlg [data-close]").click()
        time.sleep(0.2)

        driver.find_element(By.ID, "scratchBtn").click()
        time.sleep(0.3)
        shoot("scratchpad")
        driver.find_element(By.CSS_SELECTOR, "#scratchDlg [data-close]").click()
        time.sleep(0.2)

        # Settings is taller than the board/shelf dialogs — a <dialog>'s max-height is
        # tied to the viewport, not the document, so a short window would clip it (a
        # full-page screenshot only captures what's actually rendered, not what's
        # scrolled out of view inside the dialog's own internal scroll).
        driver.set_window_size(1300, 2000)
        driver.find_element(By.ID, "setBtn").click()
        time.sleep(0.3)
        shoot("settings")
        driver.find_element(By.CSS_SELECTOR, '#setForm button[value="ok"]').click()
        time.sleep(0.2)
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
