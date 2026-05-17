import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

# Ahora lo importamos directamente porque está en la misma carpeta
from helpers import realizar_login, esperar_elemento

@pytest.fixture
def driver():
    """Fixture para inicializar el navegador antes de cada test y cerrarlo al finalizar."""
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

# --- Caso de Prueba 1: Automatización de Login ---
def test_login_exitoso(driver):
    realizar_login(driver, "standard_user", "secret_sauce")
    assert "inventory.html" in driver.current_url, "No se redirigió a la página de inventario."
    header_title = esperar_elemento(driver, By.CSS_SELECTOR, ".title")
    assert header_title.text == "Products", "El título de la página no es 'Products'."

# --- Caso de Prueba 2: Navegación y Verificación del Catálogo ---
def test_verificacion_catalogo(driver):
    realizar_login(driver, "standard_user", "secret_sauce")
    assert "Swag Labs" in driver.title, "El título de la pestaña de navegación es incorrecto."
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0, "No se encontraron productos en el catálogo."
    
    primer_producto = productos[0]
    nombre = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"\n[INFO] Primer producto listado: {nombre} - Precio: {precio}")
    assert nombre != "", "El nombre del producto está vacío."
    assert precio != "", "El precio del producto está vacío."

# --- Caso de Prueba 3: Interacción con Productos (Carrito) ---
def test_agregar_al_carrito(driver):
    realizar_login(driver, "standard_user", "secret_sauce")
    btn_add_to_cart = esperar_elemento(driver, By.CLASS_NAME, "btn_inventory")
    btn_add_to_cart.click()
    
    badge_carrito = esperar_elemento(driver, By.CLASS_NAME, "shopping_cart_badge")
    assert badge_carrito.text == "1", "El contador del carrito no se incrementó correctamente."
    
    nombre_esperado = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    btn_carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    btn_carrito.click()
    
    assert "cart.html" in driver.current_url, "No se redirigió a la página del carrito."
    nombre_en_carrito = esperar_elemento(driver, By.CLASS_NAME, "inventory_item_name").text
    assert nombre_esperado == nombre_en_carrito, f"El producto {nombre_esperado} no coincide con el del carrito."