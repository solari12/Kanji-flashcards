from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.nihongo-pro.com/kanji-pal/kanji/%E4%B8%80")

# --- Tìm tất cả các hàng trong bảng ---
rows = driver.find_elements(By.CSS_SELECTOR, "table.infoTable tbody tr.sampleWord_row0, table.infoTable tbody tr.sampleWord_row1")

for row in rows:
    try:
        level = row.find_element(By.CSS_SELECTOR, "div.sampleWord_testLevel").text
        word = row.find_element(By.CSS_SELECTOR, "div.sampleWord_ruby").text
        meaning = row.find_element(By.CSS_SELECTOR, "div.sampleWord_meaning").text
        print(level, word, meaning)
    except:
        # row trống hoặc không có dữ liệu
        continue

input("Nhấn Enter để kết thúc...")
driver.quit()
