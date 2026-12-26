from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
opts = ChromeOptions()
opts.add_experimental_option("detach",True)



def test_login_testcase():
    driver = Chrome(opts)
    driver.get("https://demowebshop.tricentis.com/")
    driver.maximize_window()
    driver.implicitly_wait(10)
    driver.find_element("xpath","//a[text()='Log in']").click()
    driver.find_element("id","Email").send_keys("nadim07@gmail.com")
    driver.find_element("id","Password").send_keys("Nadim@2323")
    driver.find_element("css selector",'input[value="Log in"]').click()
    print("Logged in Successfully.....")
    sleep(3)
    driver.quit()


