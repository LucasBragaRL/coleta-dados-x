from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

chrome_options = Options()
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service, options=chrome_options)

def get_data(user, count=5):
    driver.get(f"https://x.com/{user}")
    time.sleep(7)
    
    results = []
    items = driver.find_elements(By.TAG_NAME, "article")

    for i, item in enumerate(items):
        if i >= count: break
        try:
            user_info = item.find_element(By.XPATH, './/div[@data-testid="User-Name"]').text
            content = item.find_element(By.XPATH, './/div[@data-testid="tweetText"]').text
            timestamp = item.find_element(By.TAG_NAME, 'time').get_attribute('datetime')
            
            results.append({
                "autor": user_info.replace("\n", " "),
                "descricao": content.replace("\n", " "),
                "data": timestamp
            })
        except:
            continue

    return results

data_list = get_data("NASA")
df = pd.DataFrame(data_list)
df.to_csv("dados_coletados.csv", index=False, encoding="utf-8-sig")

driver.quit()