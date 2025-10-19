
import re
from playwright.sync_api import sync_playwright, Page, expect

def test_order_creation_flow(page: Page):
    """
    Tests the complete order creation flow, including adding multiple items
    with different options, adding decorative stones, and adding tags.
    """
    # 1. Arrange: Go to the order creation page.
    page.goto("http://127.0.0.1:8000/orden/nueva/")

    # Wait for the page to be fully loaded
    expect(page.locator("body")).to_be_visible()

    # Check that the "Añadir Ítem" button is visible
    expect(page.get_by_role("button", name="Añadir Ítem")).to_be_visible()

    # 2. Act: Add the first item (a jewel with decorative stones).
    page.get_by_role("button", name="Añadir Ítem").click()

    # Wait for the modal to appear
    expect(page.locator("#addItemModal")).to_be_visible()

    # Step 1: Choose Certificate Type
    expect(page.locator("#item-step-1")).to_be_visible()
    page.locator("#tipo_certificado_modal").select_option("GC_SENCILLA")
    page.locator("#item-step-1 .next-step").click()

    # Step 2: Select what it is
    expect(page.locator("#item-step-2")).to_be_visible()
    page.locator("#que_es_modal").select_option("JOYA")
    page.locator("#item-step-2 .next-step").click()

    # Step 3: Type of Jewel
    expect(page.locator("#item-step-3")).to_be_visible()
    page.locator("#tipo_joya_modal").select_option("ANILLO")
    page.locator("#item-step-3 .next-step").click()

    # Step 4: Choose main gemstone
    expect(page.locator("#item-step-4")).to_be_visible()
    page.locator("#gema_principal_modal").select_option("Esmeralda")
    page.locator("#item-step-4 .next-step").click()

    # Step 5: Enter quantity of gems and related info
    expect(page.locator("#item-step-5")).to_be_visible()
    page.locator("#cantidad_gemas_modal").fill("1")
    page.locator("#item-step-5 .next-step").click()

    # Step 6: Details like metal, shape, weight, and comments
    expect(page.locator("#item-step-6")).to_be_visible()
    page.locator("#metal_modal").select_option("Oro")
    page.locator("#peso_gema_modal").fill("10.5")
    page.locator("#forma_gema_modal").select_option("Redonda")
    page.locator("#comentarios_modal").fill("Anillo de compromiso")

    # Add Decorative Stones
    page.get_by_role("button", name="Añadir Piedra Decorativa").click()

    # Modal for decorative stones appears
    expect(page.locator("#addDecorativeStoneModal")).to_be_visible()
    page.locator("#stone-type").fill("Diamante")
    page.locator("#stone-quantity").fill("2")
    page.locator("#stone-weight").fill("0.5")
    page.get_by_role("button", name="Guardar").click()

    # Check that the decorative stone was added to the table
    expect(page.locator("#decorative-stones-container div")).to_have_count(1)

    page.get_by_role("button", name="Añadir Ítem a la Orden").click()

    # Assert: Check that the item was added to the main page table
    expect(page.locator("#items-summary-container .card")).to_have_count(1)
    expect(page.locator("#items-summary-container .card h6")).to_have_text("Ítem 1: Esmeralda")


    # 3. Act: Add a second item (a lot of gems).
    page.get_by_role("button", name="Añadir Ítem").click()
    expect(page.locator("#addItemModal")).to_be_visible()


    # Step 1: Choose Certificate Type
    page.locator("#tipo_certificado_modal").select_option("GC_COMPLETA")
    page.locator("#item-step-1 .next-step").click()
    # Step 2: Select what it is
    page.locator("#que_es_modal").select_option("LOTE")
    page.locator("#item-step-2 .next-step").click()
    # Step 4: Main Gemstone (multi-select)
    page.locator("#gema_principal_modal").select_option(["Rubí", "Zafiro"])
    page.locator("#item-step-4 .next-step").click()
    # Step 5: Quantity
    page.locator("#cantidad_gemas_modal").fill("10")
    page.locator("#item-step-5 .next-step").click()
    # Step 6: Details
    page.locator("#peso_gema_modal").fill("25.0")
    page.locator("#forma_gema_modal").select_option("Oval")
    page.get_by_role("button", name="Añadir Ítem a la Orden").click()

    # Assert: Check that the second item was added
    expect(page.locator("#items-summary-container .card")).to_have_count(2)
    expect(page.locator("#items-summary-container .card").nth(1).locator("h6")).to_have_text("Ítem 2: Rubí,Zafiro")

    # 4. Act: Add Tags
    page.locator("#tags").select_option(["Express", "Priority"])

    # 5. Screenshot: Capture the final result for visual verification.
    page.screenshot(path="jules-scratch/verification/verification.png")

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        test_order_creation_flow(page)
        browser.close()

if __name__ == "__main__":
    main()
