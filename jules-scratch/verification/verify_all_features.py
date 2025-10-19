from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto("http://127.0.0.1:8000/orden/nueva/")

        # Add tags
        page.select_option('select#tags', ['Express', 'Priority'])

        # Add first item (Jewelry with decorative stone)
        page.click('button[data-bs-target="#addItemModal"]')
        page.click('div.certificate-card[data-value="GC_COMPLETA"]')
        page.click('button[data-value="JOYA"]')
        page.click('button[data-value="ANILLO"]')
        page.select_option('select#gema_principal_modal', 'Rubí')
        page.click('#item-wizard .next-step')
        page.fill('input#cantidad_gemas_modal', '1')
        page.click('#item-wizard .next-step')

        # Add decorative stone
        page.click('button[data-bs-target="#addDecorativeStoneModal"]')
        page.fill('input#stone-type', 'Diamante')
        page.fill('input#stone-weight', '0.05')
        page.fill('input#stone-quantity', '10')
        page.click('button#save-decorative-stone')

        page.click('button#add-item-to-order')

        # Add second item (Lot)
        page.click('button[data-bs-target="#addItemModal"]')
        page.click('div.certificate-card[data-value="ESCRITO"]')
        page.click('button[data-value="LOTE"]')
        page.select_option('select#gema_principal_modal', ['Esmeralda', 'Zafiro'])
        page.click('#item-wizard .next-step')
        page.fill('input#cantidad_gemas_modal', '20')
        page.click('#item-wizard .next-step')
        page.click('button#add-item-to-order')

        page.screenshot(path="jules-scratch/verification/verification.png")
        browser.close()

run()
