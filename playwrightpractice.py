from playwright.sync_api import sync_playwright 

def test_login(): 
    with sync_playwright() as p: 
        browser = p.chromium.launch(headless=False) 
        page = browser.new_page() 
        page.goto('https://practicetestautomation.com/practice-test-login/')
        page.fill('#username', 'student') 
        page.fill('#password', 'Password123') 
        page.click('#submit')
        
        page.wait_for_load_state("networkidle")

        # page.wait_for_url('**/logged-in-successfully') 
        
        assert 'Logged In Successfully | Practice Test Automation' in page.title() 
        
        browser.close()

if __name__ == '__main__':
    test_login()