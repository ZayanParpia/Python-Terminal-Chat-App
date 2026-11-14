\# LAN Terminal Chat



A text-only terminal chat app for your local network, built with Python sockets. Supports a main group chat and private DMs protected by a per-session key.



\## Libraries Needed



| Library | Source | Used for |

|---|---|---|

| `socket` | standard library | TCP connections |

| `threading` | standard library | handling many clients at once, send/receive at the same time |

| `datetime` | standard library | timestamps in the log |

| `secrets` | standard library | generating random session keys |

| `hmac` / `hashlib` | standard library | key verification and key fingerprints |

| `json` | standard library | structuring messages between client and server |

| `os` / `sys` | standard library | file paths, clean exit |

| `cryptography` | `pip install cryptography` | encrypting the server log file (Fernet) and, optionally, the DM key exchange (X25519) |





\## Commands



| Command | What it does |

|---|---|

| `!LIST` | Shows the IPs of everyone connected |

| `!DM` | Prompts for an IP, then sends that user a DM request |

| `!YES` / `!NO` | Accept or decline an incoming DM request |

| `!EXIT` | Leave the DM and return to the main group chat |



\## Rules



\- Text only, no images or files.

\- Max message size is \*\*1024 bytes\*\*. Longer messages are rejected and not sent.

\- Every DM message must carry the session key, otherwise the server drops it.

\- Everything is logged on the server (who, what, when) in an encrypted file.



\## Build Steps



\### 1. Project layout



```

lan-chat/

&#x20; server.py

&#x20; client.py

&#x20; protocol.py      # shared constants + message helpers

&#x20; log\_viewer.py    # decrypts and prints the log

&#x20; chat.log.enc     # created automatically

&#x20; log.key          # created automatically (keep private)

&#x20; README.md

```



\### 2. Define the protocol (`protocol.py`)



1\. Set `MAX\_BYTES = 1024`.

2\. Send messages as JSON, each prefixed with a 4-byte length so messages never get cut or merged (TCP is a stream, not packets).

3\. Message types: `chat`, `list`, `dm\_request`, `dm\_accept`, `dm\_decline`, `dm\_msg`, `exit\_dm`, `error`.

4\. Write `send\_msg(sock, dict)` and `recv\_msg(sock)` helpers that handle the length prefix.

5\. Check `len(text.encode("utf-8")) <= MAX\_BYTES` on the client (before sending) \*\*and\*\* on the server (never trust the client).



\### 3. Build the server (`server.py`)



1\. Create a TCP socket, bind to `0.0.0.0` on a port (e.g. `5000`), and `listen()`.

2\. For each connection, start a `threading.Thread` running a `handle\_client` function.

3\. Keep a dictionary of connected clients: `{ip: socket}`, protected by a `threading.Lock`.

4\. Handle incoming message types:

&#x20;  - \*\*chat\*\*: broadcast to everyone in the main room.

&#x20;  - \*\*list\*\*: reply with all connected IPs.

&#x20;  - \*\*dm\_request\*\*: forward to the target IP and mark both users as "pending".

&#x20;  - \*\*dm\_accept\*\*: generate the session key with `secrets.token\_bytes(32)`, send it to both users, set both to "in DM" mode.

&#x20;  - \*\*dm\_decline\*\*: tell the requester it was declined, clear pending state.

&#x20;  - \*\*dm\_msg\*\*: reject if the sender isn't in a DM or the key is missing/wrong, otherwise forward to the partner only.

&#x20;  - \*\*exit\_dm\*\*: clear DM state for both users and notify them.

5\. On disconnect, remove the client and end any DM they were in.



\### 4. Key verification



1\. Server sends each side the session key.

2\. Each client shows a short fingerprint (e.g. the first 8 hex chars of `sha256(key)`), so both users can confirm they match.

3\. Each client replies with a `key\_confirm` message containing an HMAC of a server-provided random challenge using the key.

4\. Server checks both HMACs. If both match, the DM opens. If either fails, the DM is cancelled.

5\. Every `dm\_msg` afterward includes a tag (HMAC of the message using the key). The server verifies the tag before forwarding.



> \*\*Security note:\*\* if the server generates and sends the key over plain sockets, anyone sniffing the network can read it. For a stronger design, have the two clients do an X25519 key exchange (via `cryptography`) through the server, so the server never sees the key. The fingerprint check then protects against a malicious server too.



\### 5. Encrypted logging



1\. On first run, generate a key with `Fernet.generate\_key()` and save it to `log.key` (restrict permissions with `os.chmod(path, 0o600)`).

2\. For every message, build a line: `\[2026-11-14 15:32:10] 192.168.1.5 (main): hello`.

3\. Encrypt the line with `Fernet(key).encrypt(...)` and append it to `chat.log.enc`, one token per line.

4\. Use a lock around log writes so threads don't interleave.

5\. Decide whether to log DM contents. If DMs are meant to be private, log only metadata (who DMed whom and when).

6\. Write `log\_viewer.py` to read the file, decrypt each line, and print it.



\### 6. Build the client (`client.py`)



1\. Ask for the server IP and connect.

2\. Start a receiver thread that continuously prints incoming messages.

3\. In the main thread, read input in a loop:

&#x20;  - Starts with `!LIST`, `!DM`, `!YES`, `!NO`, `!EXIT` → send the matching command.

&#x20;  - `!DM` → prompt for the target IP.

&#x20;  - Anything else → treat as text. Reject it if over 1024 bytes.

4\. Track state: `main`, `pending\_request`, `in\_dm`. Behave differently per state (e.g. only accept `!YES`/`!NO` when a request is pending).

5\. In DM mode, attach the session key tag to every message.



\### 7. Run it



```

\# On the host machine

python server.py



\# On every other machine on the same network

python client.py

```



