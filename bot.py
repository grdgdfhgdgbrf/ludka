import asyncio
from telethon import TelegramClient, events
from telethon.tl.types import MessageMediaDice

#настройки
API_ID = 26694251
API_HASH = '5b041e7b70b74c095435be2b74c02abf'
PHONE = '+79200089184'

CHAT_ID = -1003784544754
DEFAULT_AMOUNT = 100000
ALLOWED_USER_ID = 5356400377  # ЗАМЕНИТЕ НА ID ПОЛЬЗОВАТЕЛЯ

client = TelegramClient('userbot_session', API_ID, API_HASH)
current_amount = DEFAULT_AMOUNT

@client.on(events.NewMessage(chats=CHAT_ID, incoming=True))
async def check_dice(event):
    global current_amount
    
    if event.message.media and isinstance(event.message.media, MessageMediaDice):
        dice = event.message.media
        print(f"🎰 Вращение:={dice.emoticon}, значение={dice.value}")
        
        # Если это слоты и выпало 64 (777)
        if dice.emoticon == '🎰' and dice.value == 64:
            await event.reply(f'/send {current_amount}')
            print(f"✅ выдана награда {current_amount}")

@client.on(events.NewMessage(pattern=r'/set (\d+)', chats=CHAT_ID))
async def set_amount(event):
    global current_amount
    
    # Проверка прав
    if event.sender_id != ALLOWED_USER_ID:
        await event.reply(f'⛔')
        print(f"❌ отказано пользователю {event.sender_id}")
        return
    
    current_amount = int(event.pattern_match.group(1))
    await event.reply(f'✅ сумма изменена на: {current_amount}')

async def main():
    await client.start(phone=PHONE)
    print(f"запущен. Слежу за лудкой в чате {CHAT_ID}")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
