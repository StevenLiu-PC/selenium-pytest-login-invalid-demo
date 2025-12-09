from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_login_invalid(browser):
    """
    測試需求：
    1. 使用錯誤帳密登入 demo 網站
       URL: https://the-internet.herokuapp.com/login
       username = "weong"（故意拼錯）
       password = "wrong"
    2. 按下 Login 後,畫面要出現錯誤訊息框(id="flash")
    3. 錯誤訊息文字中應該包含：
       "Your username is invalid!"
    4. 若測試失敗，要由 conftest.py 的 hook 自動截圖
    """

    # 打開登入頁
    browser.get("https://the-internet.herokuapp.com/login")

    # 輸入錯誤帳密
    username = browser.find_element(By.ID, "username")
    username.send_keys("weong")  # 故意打錯

    password = browser.find_element(By.ID, "password")
    password.send_keys("wrong")

    # 按下 Login 按鈕
    button = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
    button.click()

    # 顯性等待錯誤訊息出現
    wait = WebDriverWait(browser, 10)
    error_box = wait.until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )

    # 驗證錯誤訊息內容
    assert "Your username is invalid!" in error_box.text 



