from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


def open_drudge(chromedriver_path: str | None = None) -> None:
    """
    Launch Chrome via Selenium and open drudgereport.com.
    If chromedriver_path is None, Selenium will look for chromedriver on PATH.
    """
    options = Options()
    options.add_argument("--start-maximized")

    service = Service(executable_path=chromedriver_path) if chromedriver_path else Service()
    driver = webdriver.Chrome(service=service, options=options)

    try:
        driver.get("https://www.drudgereport.com")
        input("Press Enter to close the browser...")
    finally:
        driver.quit()


if __name__ == "__main__":
    # Pass a custom chromedriver path if it is not already on PATH.
    open_drudge()
