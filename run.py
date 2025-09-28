from form_bot.form import Form
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time
chrome_option = Options()
chrome_option.add_argument("--incognito")
driver = webdriver.Chrome()

with Form(driver,options=chrome_option) as bot:
    bot.get_firstpage()
    bot.fill_form(name="Name",email="test@gmail.com",exp="3-5",expertise="Functional Testing",edu="Graduate")
    bot.submit_info()
    time.sleep(10)



