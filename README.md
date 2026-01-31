# CarRacingGame
The 350 Grand Prix system is that of a hybrid client-server and peer-to-peer (P2P)
architecture. The central server is responsible for user authentication, registration,
and matchmaking between players. 350 Grand Prix offers a solo option in addition
to a 2-player mode. Each of these modes has 3 levels in increasing order of
difficulty (1->3) in terms of health reduction. Once two players are successfully
matched, they disconnect from the server and establish a direct P2P connection
where game data is synchronized in real time.
The server manages persistent data such as user credentials (name, username,
email, and password) and win counts through a SQLite database, while the actual
racing gameplay happens through direct communication between clients. Clients
(players) perform: Log in or register with the central server, view a list of online
players, send or receive game requests, once matched, transition to P2P mode for
live gameplay. The P2P connection is used to exchange player states (position,
health, obstacles), allowing the game to simulate real-time interaction.
A TCP socket connection is used for communication between clients and the
central server due to its reliability. The client sends structured messages to the
server (e.g., REGISTER, LOGIN, REQUEST_MATCH), to ensure clear and
synchronous interaction during login and matchmaking.
Once players are matched, they change into peer-to-peer (P2P) communication,
also via TCP sockets, to exchange real-time gameplay data such as position,
movement commands, health, obstacle generation, and collected hearts.
All communication follows a JSON-based structure, making it easy to parse game
state objects.
