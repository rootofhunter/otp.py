import os
import re
import sys
from telethon import TelegramClient, events

# --- আপনার তথ্য ও কনফিগারেশন ---
API_ID = 33582685  
API_HASH = '135ee1c0a06690ba8066ca9d55ec24df'  

# যে যে চ্যানেল থেকে মেসেজ কপি হবে
SOURCE_CHANNELS = ['OPxFF4Chat', 'NOOBxOTP1']  

# যে চ্যানেলে মেসেজ যাবে এবং আপনার নতুন ইউজারনেম
TARGET_CHANNEL = 'rohotp'      
MY_USERNAME = '@Xyz_Zico'  

# Render-এ এনভায়রনমেন্ট ভ্যারিয়েবল থেকে স্ট্রিং সেশন নেওয়া হবে
SESSION_STRING = os.environ.get('TELEGRAM_SESSION')

if not SESSION_STRING:
    print("[!] এরর: রেন্ডারের Environment Variables-এ 'TELEGRAM_SESSION' সেট করা হয়নি!")
    sys.exit(1)

from telethon.sessions import StringSession
client = TelegramClient(StringSession(SESSION_STRING), API_ID, API_HASH)

@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):
    try:
        # ১. ফাইলটি .txt ফরম্যাটের হলে ক্যাপশন/লেখা পুরোপুরি ডিলিট করা হবে
        if event.message.file and event.message.file.name and event.message.file.name.lower().endswith('.txt'):
            event.message.message = ""  
            print("[-] .txt ফাইল পাওয়া গেছে! ক্যাপশন মুছে শুধু ফাইল পাঠানো হচ্ছে।")
        
        # ২. অন্য সব মেসেজ বা ফাইলের ক্ষেত্রে @ দিয়ে থাকা ইউজারনেম পরিবর্তন করা হবে
        elif event.message.message:
            original_text = event.message.message
            updated_text = re.sub(r'@\w+', MY_USERNAME, original_text)
            event.message.message = updated_text
            print("[-] মেসেজের ভেতরের ইউজারনেম পরিবর্তন করে আপনার ইউজারনেম বসানো হয়েছে।")

        # ফরোয়ার্ড ট্যাগ ছাড়া ক্লিনভাবে মেসেজটি আপনার চ্যানেলে পাঠানো হচ্ছে
        await client.send_message(TARGET_CHANNEL, event.message)
        print("[+] সফলভাবে ফরোয়ার্ড করা হয়েছে!\n")
            
    except Exception as e:
        print(f"[!] সমস্যা হয়েছে: {e}")

print(f"\n[+] Render-এ মাল্টি-চ্যানেল ফরওয়ার্ডার সফলভাবে চালু হয়েছে...")
print(f"[-] {SOURCE_CHANNELS} চ্যানেলের নতুন মেসেজের জন্য অপেক্ষা করা হচ্ছে।\n")

client.start()
client.run_until_disconnected()
