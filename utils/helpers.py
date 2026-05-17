from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def realizar_login(driver, usuario, password):
    """Navega a Saucedemo y realiza el inicio de sesión."""
    driver.get("https://www.saucedemo.com/")
    
    # Esperas explícitas para los campos de login
    username_field = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "user-name"))
    )
    password_field = driver.find_element(By.ID, "password")
    login_button = driver.find_element(By.ID, "login-button")
    
    username_field.send_keys(usuario)
    password_field.send_keys(password)
    login_button.click()

def esperar_elemento(driver, by, selector, tiempo=10):
    """Función auxiliar para esperar de forma explícita un elemento."""
    return WebDriverWait(driver, tiempo).until(
        EC.presence_of_element_located((by, selector))
    )