import asyncio
import websockets
import os

# Ottiene la porta impostata da Render (necessario per funzionare sul server)
PORT = int(os.environ.get("PORT", 8765))
print(f"🚀 Avvio server WebSocket su porta {PORT}")

# Insieme dei client connessi
connected_clients = set()

async def handler(websocket):
    connected_clients.add(websocket)
    print(f"📡 Nuovo client connesso ({len(connected_clients)} totali)")
    try:
        async for message in websocket:
            print(f"📨 Messaggio ricevuto: {message}")
            # Invia a tutti i client tranne a chi l’ha inviato
            for client in connected_clients:
                if client != websocket:
                    await client.send(message)
    except websockets.ConnectionClosed:
        print("❌ Client disconnesso")
    finally:
        connected_clients.remove(websocket)

async def main():
    async with websockets.serve(handler, "0.0.0.0", PORT):
        print("✅ Server pronto e in ascolto!")
        await asyncio.Future()  # Mantiene il server attivo

if __name__ == "__main__":
    asyncio.run(main())
