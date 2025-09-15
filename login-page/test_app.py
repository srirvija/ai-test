import pytest
from playwright.sync_api import sync_playwright
import threading
import time
import app

def run_app():
    app.app.run(port=5000)

def test_register_and_login():
    # Start Flask app in a separate thread
    thread = threading.Thread(target=run_app, daemon=True)
    thread.start()
    time.sleep(2)  # Wait for server to start

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto('http://localhost:5000/register')
        page.fill('input[name="username"]', 'testuser')
        page.fill('input[name="password"]', 'testpass')
        page.click('input[type="submit"]')
        assert 'Registration successful' in page.content()

        page.goto('http://localhost:5000/login')
        page.fill('input[name="username"]', 'testuser')
        page.fill('input[name="password"]', 'testpass')
        page.click('input[type="submit"]')
        assert 'Welcome, testuser!' in page.content()
        browser.close()

if __name__ == "__main__":
    test_register_and_login()
