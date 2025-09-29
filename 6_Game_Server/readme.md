# Puzzle Server Documentation

## Overview
An asynchronous Python TCP server that presents a series of riddles to clients. Players progress through levels by correctly answering each riddle.

## Server Details
- **Host**: 0.0.0.0 (all interfaces)
- **Port**: 2220
- **Protocol**: TCP
- **Encoding**: UTF-8

## Levels and Riddles
The server contains 10 levels with the following riddles:

1. I'm taken from a mine, locked in a wooden case, never released but used by almost every student. What am I?
   - Answer: pencil
   - Password prefix: skdfjaofj2353

2. The more of me you take away, the bigger I become. What am I?
   - Answer: hole
   - Password prefix: x9v2lmna84hf

3. I go up but never come down. What am I?
   - Answer: age
   - Password prefix: plq39sjf02az

4. What invention lets you see through walls?
   - Answer: window
   - Password prefix: r7tkd9qp13vs

5. What has a neck but no head?
   - Answer: bottle
   - Password prefix: mn3q8wz0lfye

6. Feed me and I live, give me a drink and I die. What am I?
   - Answer: fire
   - Password prefix: ab29kdmx47pf

7. I have cities but no houses, forests but no trees, water but no fish. What am I?
   - Answer: map
   - Password prefix: t5v8rxq1nbod

8. What gets sharper the more you use it?
   - Answer: brain
   - Password prefix: gk4h1v2m9sfe

9. I'm always in front of you but can't be seen. What am I?
   - Answer: future
   - Password prefix: zq8r1opm56lt

10. I have one eye but can't see. What am I?
    - Answer: needle
    - Password prefix: hj7s2klq90wx

## Client Commands
- `n` - Start from level 1
- `exit` - Disconnect from the server
- Enter a password to resume from a specific level

## How to Connect
Use any TCP client to connect to the server:
```bash
nc <host> 2220
```

or use telnet:
```bash
telnet <host> 2220
```

## Game Flow
1. Client connects to the server
2. Server prompts for password or 'n' to start from beginning
3. For each level:
   - Server sends the riddle
   - Client responds with an answer
   - If correct, client advances to next level
   - If incorrect, client can try again
4. If client disconnects, they receive a password to resume progress
5. Completing all levels results in a victory message

## Server Setup
1. Ensure Python 3.7+ is installed
2. Run the server:
```bash
python3 server.py
```
3. The server will start listening on port 2220

## Error Handling
- The server handles client disconnections gracefully
- Incorrect passwords default to starting from level 1
- All network errors are caught and logged

## Implementation Notes
- Uses Python's asyncio library for asynchronous operation
- No external dependencies required
- Simple text-based protocol
- Case-insensitive answer checking
