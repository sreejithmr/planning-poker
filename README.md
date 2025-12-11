# Planning Poker

A real-time collaborative planning poker application for agile teams. Estimate story points together with your team members in a fun and interactive way!

## Features

- **Real-time Collaboration**: All team members see updates instantly
- **Multiple Rooms**: Create separate rooms for different teams or planning sessions
- **Standard Fibonacci Scale**: Use standard story point values (0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, ?, ☕)
- **Vote Revelation**: Votes are hidden until everyone has voted or the facilitator reveals them
- **Statistics**: Automatic calculation of average, min, max, and vote distribution
- **Story Context**: Add story descriptions to keep everyone aligned
- **Simple Setup**: Just run the server and share the room ID with your team

## Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. Navigate to the planning-poker directory:
```bash
cd planning-poker
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

### Running the Server

Start the server with:
```bash
python server.py
```

You'll see output like this:
```
============================================================
🎯 Planning Poker Server Starting...
============================================================

📍 Local URL: http://localhost:5000
🌐 Network URL: http://192.168.1.100:5000

💡 Share the Network URL with your team members!
============================================================
```

### Accessing the Application

- **For you**: Open http://localhost:5000 in your browser
- **For team members**: Share the Network URL (e.g., http://192.168.1.100:5000) with your team

## How to Use

### Creating a Room

1. Enter your name
2. Enter a room name (optional)
3. Click "Create Room"
4. Share the Room ID with your team members

### Joining a Room

1. Enter your name
2. Enter the Room ID shared by the room creator
3. Click "Join Room"

### Playing Planning Poker

1. **Enter Story**: Type or paste the story/task description in the text area at the top
2. **Vote**: Click on a card to cast your vote
3. **Reveal**: When everyone has voted, click "Reveal Votes" to show all votes
4. **View Results**: See the average, min, max, and distribution of votes
5. **Next Round**: Click "Reset Round" to start estimating the next story

## Card Values

- **0-89**: Fibonacci sequence for standard story point estimation
- **?**: Used when you're unsure or need more information
- **☕**: Coffee break card - suggests taking a break

## Technical Details

### Architecture

- **Backend**: Flask + Flask-SocketIO for real-time WebSocket communication
- **Frontend**: Vanilla JavaScript with Socket.IO client
- **State Management**: In-memory session storage (resets when server restarts)

### Network Requirements

- All participants must be on the same network (or you can use port forwarding/ngrok for remote access)
- Default port: 5000 (configurable in server.py)

### Browser Compatibility

Works with all modern browsers that support WebSockets:
- Chrome/Edge 88+
- Firefox 85+
- Safari 14+

## Troubleshooting

### Can't connect to the server

1. Make sure the server is running
2. Check that you're using the correct URL
3. Verify you're on the same network (for Network URL)
4. Check firewall settings if needed

### Votes not updating in real-time

1. Check your internet/network connection
2. Refresh the page
3. Rejoin the room if needed

### Server won't start

1. Make sure port 5000 is not already in use
2. Check that all dependencies are installed: `pip install -r requirements.txt`
3. Verify you have Python 3.8 or higher: `python --version`

## Advanced Usage

### Using with Remote Team Members

If your team members are not on the same local network, you can use:

1. **ngrok** (easiest for testing):
```bash
# Install ngrok from https://ngrok.com/
ngrok http 5000
# Share the ngrok URL with your team
```

2. **Port Forwarding**: Configure your router to forward port 5000 to your machine

3. **Deploy to a server**: Deploy the application to a cloud server (AWS, Heroku, DigitalOcean, etc.)

### Customizing Card Values

Edit the `CARD_VALUES` list in `server.py`:
```python
CARD_VALUES = ['0', '1', '2', '3', '5', '8', '13', '21', '34', '55', '89', '?', '☕']
```

### Changing the Port

Modify the last line in `server.py`:
```python
socketio.run(app, host='0.0.0.0', port=5000, debug=True)  # Change 5000 to your desired port
```

## Development

### Project Structure

```
planning-poker/
├── server.py              # Main Flask application and WebSocket handlers
├── templates/
│   ├── index.html        # Landing page for creating/joining rooms
│   └── room.html         # Planning poker game room interface
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

### Contributing

Feel free to fork and modify this application for your team's needs!

## License

This is a simple planning poker implementation. Feel free to use and modify as needed.

## Support

For issues or questions, please check the troubleshooting section above or modify the code to fit your needs.

---

Happy Planning! 🎯