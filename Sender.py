import asyncio
from pyrogram import Client

API_ID = ""
API_HASH = ""

Groups = [
    "Link",
    "Link(add with @"
]

Text = "Yo"
Text_time = 900

async def main():
    app = Client("my_account", api_id=API_ID, api_hash=API_HASH)
    await app.start()
    
    while True:
        for grup in Groups:
            try:
                await app.send_message(chat_id=grup, text=Text)
            except Exception as e:
                print(f"404({grup}): {e}")
        
        await asyncio.sleep(Text_time)

    await app.stop()

if __name__ == "__main__":
    asyncio.run(main())