import asyncio
from colorama import Fore, Style, init

init(autoreset=True)

username = None

CLIENT_BANNER = f"{Fore.CYAN}\n=============================\n      WELCOME TO CHAT\n=============================\n{Style.RESET_ALL}"


async def async_input(prompt: str):
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, input, prompt)


async def read_from_server(reader):
    while True:
        try:
            data = await reader.readline()
            if not data:
                print(
                    Fore.RED + "\n[!] Server closed the connection\n" + Style.RESET_ALL
                )
                break
            message = data.decode().strip()
            if message:
                print(f"\n{message}")
        except Exception as e:
            print(
                Fore.RED + f"\n[!] Error reading from server: {e}\n" + Style.RESET_ALL
            )
            break


async def write_to_server(writer, read_task):
    while True:
        msg = await async_input(f"{Fore.YELLOW}You: {Style.RESET_ALL}")
        writer.write((msg + "\n").encode())
        await writer.drain()
        if msg.lower() == "exit":
            print(Fore.GREEN + "\n[✓] Disconnecting from Server\n" + Style.RESET_ALL)
            read_task.cancel()
            break


async def main():
    global username
    print(CLIENT_BANNER, end="\n")

    reader, writer = await asyncio.open_connection("::1", 9999)

    # Ask username once
    username = await async_input(f"{Fore.YELLOW}Enter username: {Style.RESET_ALL}")
    writer.write((username + "\n").encode())
    await writer.drain()

    # Start async read and write
    read_task = asyncio.create_task(read_from_server(reader))
    await write_to_server(writer, read_task)

    writer.close()
    await writer.wait_closed()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except Exception as e:
        print(Fore.RED + f"[!] Runtime Error: {e}\n" + Style.RESET_ALL)
