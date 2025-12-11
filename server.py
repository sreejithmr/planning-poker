#!/usr/bin/env python3
"""
Planning Poker Server
A real-time collaborative planning poker application for agile teams.
"""

from flask import Flask, render_template, request
from flask_socketio import SocketIO, emit, join_room, leave_room
import uuid
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'planning-poker-secret-key'
socketio = SocketIO(app, cors_allowed_origins="*")

# Store game sessions in memory
games = {}

# All available card values (50 options)
ALL_CARD_VALUES = [
    '0', '0.5', '1', '1.5', '2', '2.5', '3', '3.5', '4', '4.5',
    '5', '5.5', '6', '6.5', '7', '7.5', '8', '8.5', '9', '9.5',
    '10', '13', '16', '20', '21', '25', '30', '34', '40', '50',
    '55', '60', '70', '80', '89', '90', '100', '120', '150', '200',
    '∞', '?', '☕', '🔥', '⚡', '💯', 'XS', 'S', 'M', 'L', 'XL'
]

# Default Fibonacci sequence for story points
DEFAULT_CARD_VALUES = ['0', '1', '2', '3', '5', '8', '13', '21', '34', '55', '89', '?', '☕']


class Game:
    def __init__(self, room_id, room_name, card_values=None):
        self.room_id = room_id
        self.room_name = room_name
        self.players = {}
        self.votes = {}
        self.revealed = False
        self.current_story = ""
        self.card_values = card_values if card_values else DEFAULT_CARD_VALUES
        self.created_at = datetime.now()

    def add_player(self, player_id, player_name):
        self.players[player_id] = {
            'name': player_name,
            'connected': True,
            'joined_at': datetime.now().isoformat()
        }

    def remove_player(self, player_id):
        if player_id in self.players:
            del self.players[player_id]
        if player_id in self.votes:
            del self.votes[player_id]

    def cast_vote(self, player_id, vote):
        if player_id in self.players:
            self.votes[player_id] = vote

    def reveal_votes(self):
        self.revealed = True

    def reset_votes(self):
        self.votes = {}
        self.revealed = False
        self.current_story = ""

    def get_state(self):
        return {
            'room_id': self.room_id,
            'room_name': self.room_name,
            'players': self.players,
            'votes': self.votes if self.revealed else {pid: '✓' for pid in self.votes},
            'revealed': self.revealed,
            'current_story': self.current_story,
            'vote_count': len(self.votes),
            'player_count': len(self.players)
        }

    def get_results(self):
        if not self.revealed:
            return None

        numeric_votes = []
        vote_distribution = {}

        for player_id, vote in self.votes.items():
            if vote in vote_distribution:
                vote_distribution[vote] += 1
            else:
                vote_distribution[vote] = 1

            if vote.isdigit():
                numeric_votes.append(int(vote))

        results = {
            'distribution': vote_distribution,
            'total_votes': len(self.votes)
        }

        if numeric_votes:
            results['average'] = round(sum(numeric_votes) / len(numeric_votes), 1)
            results['min'] = min(numeric_votes)
            results['max'] = max(numeric_votes)

        return results


@app.route('/')
def index():
    return render_template('index.html', all_card_values=ALL_CARD_VALUES, default_card_values=DEFAULT_CARD_VALUES)


@app.route('/room/<room_id>')
def room(room_id):
    return render_template('room.html', room_id=room_id)


@socketio.on('create_room')
def handle_create_room(data):
    room_id = str(uuid.uuid4())[:8]
    room_name = data.get('room_name', 'Planning Poker Room')
    selected_cards = data.get('card_values', None)

    games[room_id] = Game(room_id, room_name, selected_cards)

    emit('room_created', {
        'room_id': room_id,
        'room_name': room_name
    })


@socketio.on('join_room')
def handle_join_room(data):
    room_id = data.get('room_id')
    player_name = data.get('player_name', 'Anonymous')
    player_id = request.sid

    if room_id not in games:
        emit('error', {'message': 'Room not found'})
        return

    join_room(room_id)

    game = games[room_id]
    game.add_player(player_id, player_name)

    emit('joined_room', {
        'player_id': player_id,
        'game_state': game.get_state(),
        'card_values': game.card_values
    })

    emit('player_joined', {
        'player_id': player_id,
        'player_name': player_name,
        'game_state': game.get_state()
    }, room=room_id)


@socketio.on('leave_room')
def handle_leave_room(data):
    room_id = data.get('room_id')
    player_id = request.sid

    if room_id in games:
        game = games[room_id]
        player_name = game.players.get(player_id, {}).get('name', 'Unknown')
        game.remove_player(player_id)

        leave_room(room_id)

        emit('player_left', {
            'player_id': player_id,
            'player_name': player_name,
            'game_state': game.get_state()
        }, room=room_id)

        # Clean up empty rooms
        if len(game.players) == 0:
            del games[room_id]


@socketio.on('cast_vote')
def handle_cast_vote(data):
    room_id = data.get('room_id')
    vote = data.get('vote')
    player_id = request.sid

    if room_id not in games:
        emit('error', {'message': 'Room not found'})
        return

    game = games[room_id]
    game.cast_vote(player_id, vote)

    emit('vote_cast', {
        'player_id': player_id,
        'game_state': game.get_state()
    }, room=room_id)


@socketio.on('reveal_votes')
def handle_reveal_votes(data):
    room_id = data.get('room_id')

    if room_id not in games:
        emit('error', {'message': 'Room not found'})
        return

    game = games[room_id]
    game.reveal_votes()

    emit('votes_revealed', {
        'game_state': game.get_state(),
        'results': game.get_results()
    }, room=room_id)


@socketio.on('reset_votes')
def handle_reset_votes(data):
    room_id = data.get('room_id')

    if room_id not in games:
        emit('error', {'message': 'Room not found'})
        return

    game = games[room_id]
    game.reset_votes()

    emit('votes_reset', {
        'game_state': game.get_state()
    }, room=room_id)


@socketio.on('update_story')
def handle_update_story(data):
    room_id = data.get('room_id')
    story = data.get('story', '')

    if room_id not in games:
        emit('error', {'message': 'Room not found'})
        return

    game = games[room_id]
    game.current_story = story

    emit('story_updated', {
        'story': story
    }, room=room_id)


@socketio.on('disconnect')
def handle_disconnect():
    player_id = request.sid

    # Find and remove player from all rooms
    for room_id, game in list(games.items()):
        if player_id in game.players:
            player_name = game.players[player_id].get('name', 'Unknown')
            game.remove_player(player_id)

            emit('player_left', {
                'player_id': player_id,
                'player_name': player_name,
                'game_state': game.get_state()
            }, room=room_id)

            # Clean up empty rooms
            if len(game.players) == 0:
                del games[room_id]


if __name__ == '__main__':
    import socket
    import os

    # Get port from environment variable (for deployment) or use 5000
    port = int(os.environ.get('PORT', 5000))

    # Check if running in production
    is_production = os.environ.get('ENVIRONMENT') == 'production'

    # Try to get the local IP address
    local_ip = '127.0.0.1'
    try:
        # Create a socket to determine the local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
    except Exception:
        # Fallback to hostname method
        try:
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
        except Exception:
            local_ip = '127.0.0.1'

    print("\n" + "="*60)
    print("🎯 Planning Poker Server Starting...")
    print("="*60)
    print(f"\n📍 Local URL: http://localhost:{port}")
    if local_ip != '127.0.0.1':
        print(f"🌐 Network URL: http://{local_ip}:{port}")
        print("\n💡 Share the Network URL with your team members!")
    else:
        print("🌐 Network URL: Could not determine (use localhost or find your IP manually)")
        print("\n💡 Find your IP with: ifconfig (Mac/Linux) or ipconfig (Windows)")
    print("="*60 + "\n")

    # Run with appropriate settings for production vs development
    socketio.run(
        app,
        host='0.0.0.0',
        port=port,
        debug=not is_production,
        allow_unsafe_werkzeug=not is_production
    )
