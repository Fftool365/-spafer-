import asyncio
import websockets

clients = {}  # {websocket: username}

async def handler(ws):
    try:
        username = await ws.recv()   # первое сообщение = ник
        clients[ws] = username
        print(f"{username} подключился")

        async for msg in ws:
            text = f"{username}: {msg}"
            print(text)
            for client in list(clients):
                if client != ws:
                    await client.send(text)
    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        if ws in clients:
            print(f"{clients[ws]} отключился")
            del clients[ws]

async def main():
    async with websockets.serve(handler, "0.0.0.0", 10000):
        print("Сервер запущен")
        await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())