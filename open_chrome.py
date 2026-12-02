import sys
import webbrowser

def open_in_chrome(url):
    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    chrome_paths = [
        "C:/Program Files/Google/Chrome/Application/chrome.exe %s",           
        "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe %s",     
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome %s",    
        "/usr/bin/google-chrome %s",                                          
        "/usr/bin/chromium-browser %s",                                       
    ]

    for path in chrome_paths:
        try:
            browser = webbrowser.get(path)
            browser.open(url)
            print(f"✅ Opened in Chrome: {url}")
            return
        except webbrowser.Error:
            continue

    print("⚠️  Chrome not found, opening in default browser...")
    webbrowser.open(url)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python open_chrome.py <website-link>")
        sys.exit(1)

    open_in_chrome(sys.argv[1])