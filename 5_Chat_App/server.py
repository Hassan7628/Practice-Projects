import asyncio
import socket
from collections import deque
from colorama import Fore, Style, init

init(autoreset=True)

HOST = "::"
PORT = 9999

connections = set()
user_table = {}
message_history = deque(maxlen=10)

SERVER_BANNER = f"{Fore.CYAN}\n=============================\n      WELCOME TO CHAT\n=============================\n{Style.RESET_ALL}"


async def broadcast_message(msg, sender=None, save=True):
    if save:
        message_history.append(msg)
    for conn in list(connections):
        if conn != sender and not conn.is_closing():
            conn.write((msg + "\n").encode())
            await conn.drain()


async def register_user(reader, writer):
    # Read username from client (server never prompts)
    raw = await reader.readline()
    nickname = raw.decode().strip()
    if not nickname:
        nickname = f"User{writer.get_extra_info('peername')[1]}"

    user_table[writer] = nickname
    print(
        Fore.GREEN
        + f"[+] {nickname} joined from {writer.get_extra_info('peername')}\n"
        + Style.RESET_ALL
    )

    # Send history to new user
    if message_history:
        writer.write(b"\n--- Last 10 Messages ---\n")
        for msg in message_history:
            writer.write((msg + "\n").encode())
        writer.write(b"------------------------\n\n")
        await writer.drain()

    join_msg = f"*** {nickname} has joined the chat ***"
    await broadcast_message(join_msg, sender=writer)
    return nickname


async def client_handler(reader, writer):
    addr = writer.get_extra_info("peername")
    connections.add(writer)

    try:
        nickname = await register_user(reader, writer)

        while True:
            raw = await reader.readline()
            if not raw:
                print(Fore.YELLOW + f"[-] {nickname} disconnected\n" + Style.RESET_ALL)
                break

            message = raw.decode().strip()
            if not message:
                continue

            if message.lower() == "exit":
                print(Fore.YELLOW + f"[-] {nickname} exited\n" + Style.RESET_ALL)
                break

            print(Fore.CYAN + f"[{nickname}] {message}" + Style.RESET_ALL)
            await broadcast_message(f"{nickname}: {message}", sender=writer)

    except ConnectionResetError:
        print(
            Fore.RED + f"[!] {nickname} unexpectedly disconnected!\n" + Style.RESET_ALL
        )

    finally:
        if writer in connections:
            connections.remove(writer)
        if writer in user_table:
            departed = user_table.pop(writer)
            await broadcast_message(f"*** {departed} has left the chat ***")
        writer.close()
        await writer.wait_closed()
        print(Fore.YELLOW + f"[-] Closed connection with {addr}\n" + Style.RESET_ALL)


async def main():
    print(SERVER_BANNER, end="\n")

    sock = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.setsockopt(socket.IPPROTO_IPV6, socket.IPV6_V6ONLY, 0)
    sock.bind((HOST, PORT))
    sock.listen(5)
    sock.setblocking(False)

    server = await asyncio.start_server(client_handler, sock=sock)
    print(
        Fore.GREEN
        + f"[✓] Server listening on TCP port {PORT} (IPv4 + IPv6)\n"
        + Style.RESET_ALL
    )

    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(Fore.RED + f"[!] Runtime Error: {e}\n" + Style.RESET_ALL)
