import os
import webbrowser

def execute(action,target):
    if action == "open_app":
        open_app(target)

    elif action == "search_web":
        search_web(target)

    else:
        print("No actions executed")

def open_app(app_name):
    try:
        os.startfile(app_name)
        print(f"Opened {app_name}")
    except Exception as e:
        print(f"Failed to open app : {app_name}")
        print(e)

def search_web(query):
    if not query:
        print("Empty search query")
        return
    
    url = f"https://www.google.com/search?q={query}"
    webbrowser.open(url)
    print(f"Opened search results for : {query}")