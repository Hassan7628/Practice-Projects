import asyncio

HOST = "0.0.0.0"
PORT = 2220

levels = [
    {
        "question": "I’m taken from a mine, locked in a wooden case, never released but used by almost every student. What am I?",
        "answer": "pencil",
        "password_prefix": "skdfjaofj2353",
    },
    {
        "question": "The more of me you take away, the bigger I become. What am I?",
        "answer": "hole",
        "password_prefix": "x9v2lmna84hf",
    },
    {
        "question": "I go up but never come down. What am I?",
        "answer": "age",
        "password_prefix": "plq39sjf02az",
    },
    {
        "question": "What invention lets you see through walls?",
        "answer": "window",
        "password_prefix": "r7tkd9qp13vs",
    },
    {
        "question": "What has a neck but no head?",
        "answer": "bottle",
        "password_prefix": "mn3q8wz0lfye",
    },
    {
        "question": "Feed me and I live, give me a drink and I die. What am I?",
        "answer": "fire",
        "password_prefix": "ab29kdmx47pf",
    },
    {
        "question": "I have cities but no houses, forests but no trees, water but no fish. What am I?",
        "answer": "map",
        "password_prefix": "t5v8rxq1nbod",
    },
    {
        "question": "What gets sharper the more you use it?",
        "answer": "brain",
        "password_prefix": "gk4h1v2m9sfe",
    },
    {
        "question": "I’m always in front of you but can’t be seen. What am I?",
        "answer": "future",
        "password_prefix": "zq8r1opm56lt",
    },
    {
        "question": "I have one eye but can’t see. What am I?",
        "answer": "needle",
        "password_prefix": "hj7s2klq90wx",
    },
]


async def handle_client(reader, writer):
    addr = writer.get_extra_info("peername")
    print(f"\nConnection from {addr}")

    try:
        writer.write(b"Please Enter The Password or (n) to start at level 1...\n> ")
        await writer.drain()

        pass_input = (
            (await reader.readline()).decode(errors="ignore").replace("\r", "").strip()
        )
        if pass_input.lower() == "exit":
            writer.write(b"Goodbye!\n")
            await writer.drain()
            return

        current_level = 0
        if pass_input and pass_input.lower() != "n":
            for i, d in enumerate(levels):
                if d["password_prefix"] == pass_input:
                    current_level = i + 1  # start after this level
                    break
            else:
                writer.write(b"Incorrect Password! Starting from level 1...\n")

        # main game loop
        for i in range(current_level, len(levels)):
            level = levels[i]
            writer.write(f"Level {i+1}: {level['question']}\n> ".encode())
            await writer.drain()

            while True:
                line = await reader.readline()
                if not line:
                    print(f"Client {addr} disconnected.")
                    return

                answer = line.decode(errors="ignore").replace("\r", "").strip().lower()
                if answer == "exit":
                    writer.write(
                        f"Goodbye! Password for level {current_level+1} is: {levels[current_level]['password_prefix']}\n".encode()
                    )
                    await writer.drain()
                    print(f"Client {addr} exited.")
                    return

                if answer == level["answer"].lower():
                    writer.write(b"Correct! Moving to next level...\n")
                    await writer.drain()
                    break
                else:
                    writer.write(b"Incorrect! Try again...\n> ")
                    await writer.drain()

        writer.write(b"\nCongratulations! You finished all levels!\n")
        await writer.drain()

    except Exception as e:
        print(f"Error with client {addr}: {e}")

    finally:
        writer.close()
        await writer.wait_closed()
        print(f"Connection with {addr} closed.")


async def main():
    server = await asyncio.start_server(handle_client, HOST, PORT)
    print(f"\nPuzzle Server started on PORT: {PORT}...")

    async with server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
