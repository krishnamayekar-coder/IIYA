import os

def send_whatsapp(contact, message):
    script = f'''
    tell application "WhatsApp"
        activate
        send "{message}" to chat "{contact}"
    end tell
    '''
    os.system(f"osascript -e '{script}'")
