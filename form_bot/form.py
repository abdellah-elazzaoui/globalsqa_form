from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


import form_bot.constants as const


class Form(webdriver.Chrome):
    def __init__(self,driver, options = None, service = None, keep_alive = True):
        self.driver = driver
        self.keep_alive = keep_alive
        super().__init__(options, service, keep_alive)
        self.maximize_window()
        self.implicitly_wait(10)

    def __exit__(self, exc_type, exc, traceback):
        if not self.keep_alive:
            return super().__exit__(exc_type, exc, traceback)

    def get_firstpage(self):
        self.get(const.base_link)   

    def fill_form(self, name: str,email:str,exp:str,expertise:str,edu:str):
        name_input = self.find_element(By.ID, "g2599-name")
        name_input.send_keys(name)
        email_input = self.find_element(By.ID,"g2599-email")
        email_input.send_keys(email)
        option=self.find_element(By.CSS_SELECTOR,f'option[value="{exp}"]')
        option.click()
        expertise = self.find_element(By.CSS_SELECTOR,f'input[value="{expertise}"]')
        expertise.click()
        education = self.find_element(By.CSS_SELECTOR,f'input[value="{edu}"]')
        education.click()

    def submit_info(self):
        button_submit = self.find_element(By.CLASS_NAME,'pushbutton-wide')
        button_submit.click()
        print("Form Submitted")    



