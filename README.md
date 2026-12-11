![Project diagram](Diagram.png)

# 💬 LAN Terminal Chat

A text-based chat application that uses TCP sockets for group messages and direct peer-to-peer messages. The server listens for group-chat clients on port `5512`. Direct messages use a separate connection on port `2009`.

## 🗂️ Project files

| File or folder | Purpose |
|---|---|
| `Server.py` | Accepts group-chat connections, handles `!LIST` and DM requests, broadcasts messages, and exports server messages. |
| `Client.py` | Connects to the server, sends commands and messages, receives server messages, and starts the DM flow. |
| `DM.py` | Listens for a direct connection and sends and receives DM messages. |
| `DM_RECEIVE.py` | Connects to the other user’s DM listener and sends and receives DM messages. |
| `EXPORT/` | Created automatically for exported chat messages. The path is relative to the directory the script is run from. |
| `README.md` | Project documentation. |
| `Diagram.png` | Project architecture diagram. |

The scripts use Python standard-library modules. `Server.py` imports `tkinter`, but does not create a GUI. No third-party packages are used by the current chat code.

## 🔄 How the project flows

### 1. Start the server

Run `Server.py`. It asks for an IP address to bind to and listens on port `5512`. For each client that connects, the server stores its socket and IP address and starts a handler thread. A separate background thread reads queued messages, writes them to the export file, and broadcasts them to connected clients.

### 2. Connect clients

Run `Client.py`. It asks the user to choose a terminal text color, then asks for the server IP address and port. The client starts a receiver thread while the main thread waits for keyboard input.

### 3. Send group messages

The client encodes entered messages as UTF-8 and sends them to the server. The server queues the received text, sender IP address, and receive time. The broadcast thread formats a line with the sender IP and timestamp, appends it to the server export, and sends it to connected clients.

The client also appends received server data to its own export file.

### 4. Request a direct message

Use `!LIST` to ask the server for the connected IP addresses and their current indexes. The client prints instructions for sending a DM request when `!DM` is entered. To request a DM, send `!DM:INDEX`, replacing `INDEX` with the target’s current list index.

The server sends a DM request to the selected client. That client is prompted to enter `y` or `n`:

- If accepted, the receiving client closes its group-chat connection and starts `DM.py` as a listener on port `2009`.
- The server sends the requester a message containing the target IP address. The requesting client closes its group-chat connection and calls `DM_RECEIVE.py` to connect to that IP on port `2009`.
- If declined, the server sends a rejection message to the requester.

### 5. Exchange direct messages

`DM.py` binds to `0.0.0.0:2009`, accepts one connection, sends a `HELLO!` greeting, and starts a receiver thread. `DM_RECEIVE.py` connects to the target IP on port `2009` and starts its own receiver thread.

Each side can enter messages in the terminal. The sender writes its message to the export, and the receiver writes the received message with a timestamp and sender label. Direct messages travel over the peer connection, not through the group-chat broadcast thread.

## ⌨️ Commands

| Input | Current behavior |
|---|---|
| `!LIST` | Asks the server to send the connected IP addresses with indexes. |
| `!DM` | Sends the text `!DM` and prints instructions for the DM request process. |
| `!DM:INDEX` | Asks the server to send a DM request to the client at that index. |
| `y` | Accepts a DM request when prompted. |
| `n` | Declines a DM request when prompted. |
| `!CLOSE` | Closes the group-chat connection. In the DM scripts, it sends the text and then exits the process. |

The server uses the indexes from its current connection list. Those indexes can change when clients disconnect.

## 📤 Message exports

The scripts create the `EXPORT/` folder if it does not exist. They append messages to files in that folder.

- `Server.py` exports received group-chat payloads with the sender IP and timestamp.
- `Client.py` exports received server data.
- `DM.py` exports sent messages as `YOU` and received messages with the peer IP.
- `DM_RECEIVE.py` exports sent messages as `YOU` and received messages as `DM USER`. Its DM entries include a timestamp and message.

The server and DM scripts use `EXPORT.md` when it does not exist. If it already exists when a script starts, they select a date-named export file instead. `Client.py` uses a date-and-time name when `EXPORT.md` already exists.

## ⏱️ Client rate limit

`Client.py` starts a daemon thread that increments `rate_timer` once per second and resets it at `10`. The normal-message path checks whether `rate_limit > 6` and `rate_timer < 10`. When that condition is true, the client displays a wait message instead of sending the message. It resets `rate_limit` when `rate_timer` is `0` in that blocked path.

The name `timer_seconds` is used both for a module-level value and for a function. Defining the function replaces the value bound to that name. The counter used by the rate check is `rate_timer`.

## ⚠️ Error handling

- `Client.py` retries the server-address prompt when `socket.gaierror` occurs.
- The client’s main send loop catches `OSError` without displaying a message. Its receiver returns when it catches `ConnectionAbortedError`.
- `Server.py` removes a client from its connection and IP lists when the client sends `!CLOSE`, sends an empty payload, or triggers the caught connection-reset path.
- The server uses `except ConnectionResetError or ConnectionAbortedError`. In Python, that expression selects `ConnectionResetError`, so `ConnectionAbortedError` is not caught by that clause.
- `DM.py` exits the process when it catches `KeyboardInterrupt`. Its receive loop stops when the socket returns an empty payload.
- `DM_RECEIVE.py` stops receiving when the socket returns an empty payload. Its send loop catches `OSError` and ignores it.
- File, socket, and input errors not covered by these handlers can terminate the relevant script or thread.

## 🔌 Network and message details

- The group-chat server port is `5512`.
- The direct-message listener port is `2009`.
- Messages are encoded as UTF-8 text.
- The scripts call `recv(1024)`, which reads up to 1024 bytes per call. They do not explicitly reject longer messages or use a length-prefixed message format.
- The current code sends plain text over TCP. It does not implement encryption, session keys, HMAC verification, or authentication.
- Group-chat and DM connections are separate. Accepting a DM closes the client’s group-chat socket before the direct connection begins.

## ▶️ Run the project

## 🎬 Demo

[DEMO.mp4](file:///c%3A/Users/ikepa/OneDrive/Pictures/Python_LAN_CHAT/Video%20Demo/DEMO.mp4)

Open separate terminals in the project folder.

**Terminal 1, start the server:**

```text
python Server.py
```

Enter the IP address the server should bind to.

**Terminal 2 and later, start clients:**

```text
python Client.py
```

Choose a color, enter the server IP address, and enter port `5512`. The machines must be able to reach each other over the required ports.