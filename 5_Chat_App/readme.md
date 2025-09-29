# SIMPLE CHAT APP

## Features:

* Core: Multiple TCP client connections, message sending & broadcasting, asynchronous message receiving.
* Extra: Usernames, message history, commands (/list, /whisper, /quit), basic error handling.

## Non-Features:

* No GUI, file transfer, or strong authentication.
* Not designed for large-scale production use.
* UDP support is optional (bonus).

## Acceptance Criteria:

* Multiple clients can connect and exchange messages simultaneously.
* Client A’s messages are received by Client B within ~1 second.
* Server handles client disconnects without crashing.
* (Bonus) Usernames are displayed correctly, and new clients receive recent message history.

## Setup:

* Clone the repository.
* Run the server (python server.py).
* Run clients (python client.py) and start chatting.

## Chat Protocol (JSON Lines):

* All messages are JSON objects, one per line (\n).
* Required fields: type, from.
* Encoded in UTF-8.

**Message Types:**

* Join: {"type": "join", "from": "Alice"}
* Message: {"type": "message", "from": "Alice", "body": "Hello!", "timestamp": "2025-09-16T07:00:00"}
* Command: {"type": "command", "from": "Bob", "command": "/list"}
* History: {"type": "history", "messages": [...]}
* System: {"type": "system", "body": "Alice has joined"}