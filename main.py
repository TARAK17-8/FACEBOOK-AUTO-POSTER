import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.options import Options
from selenium.common.exceptions import TimeoutException, NoSuchElementException


# Step 1: Load Credentials from Environment Variables
def load_credentials():
    email = os.getenv("FB_EMAIL")
    password = os.getenv("FB_PASSWORD")

    if not email or not password:
        raise ValueError("Please set FB_EMAIL and FB_PASSWORD environment variables.")

    return email, password


# Step 2: Initialize WebDriver
def create_driver():
    options = Options()
    options.set_preference("dom.webdriver.enabled", False)
    options.set_preference("useAutomationExtension", False)

    driver = webdriver.Firefox(options=options)
    driver.maximize_window()
    return driver


# Step 3: Login to Facebook
def login_to_facebook(driver, email, password):
    wait = WebDriverWait(driver, 20)

    driver.get("https://www.facebook.com")

    email_box = wait.until(
        EC.element_to_be_clickable((By.NAME, "email"))
    )
    email_box.clear()
    email_box.send_keys(email)

    password_box = wait.until(
        EC.element_to_be_clickable((By.NAME, "pass"))
    )
    password_box.clear()
    password_box.send_keys(password)

    # Submit login form
    password_box.submit()

    # Wait for navigation away from login page
    wait.until(lambda d: "login" not in d.current_url.lower())


# Step 4: Click "Create Post"
def click_create_post(driver):
    wait = WebDriverWait(driver, 20)

    create_post_area = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[contains(text(),'What')]")
        )
    )
    create_post_area.click()


# Step 5: Type Status Message
def type_status(driver, message):
    wait = WebDriverWait(driver, 20)

    post_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//div[@role='textbox']")
        )
    )
    post_box.click()
    post_box.send_keys(message)


# Step 6: Click Post Button
def click_post_button(driver):
    wait = WebDriverWait(driver, 20)

    post_button = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//span[text()='Post']")
        )
    )
    driver.execute_script("arguments[0].click();", post_button)


# Main Execution Block
def main():
    driver = None
    try:
        email, password = load_credentials()
        driver = create_driver()

        print("Logging into Facebook...")
        login_to_facebook(driver, email, password)

        print("Opening post creator...")
        click_create_post(driver)

        print("Typing status...")
        type_status(driver, "This post was created using Selenium automation.")

        print("Posting...")
        click_post_button(driver)

        print("Post submitted successfully!")

        input("Press Enter to close browser...")

    except TimeoutException:
        print("A page element took too long to load. Facebook may have changed its structure.")

    except NoSuchElementException:
        print("An expected element was not found. The page structure might have changed.")

    except Exception as e:
        print("Unexpected error occurred:", e)

    finally:
        if driver:
            driver.quit()


if __name__ == "__main__":
    main()