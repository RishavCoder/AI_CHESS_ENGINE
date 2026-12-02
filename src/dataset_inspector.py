import chess.pgn as gamer
from collections import Counter

def inspect_pgn_file(file_path):
    total_games = 0
    results = Counter()
    players = Counter()
    openings = Counter()
    events = set()
    elos = []

    with open("C:/Users/Lenovo/AI_CHESS_ENGINE/dataset/raw/master_games (1).pgn", encoding="utf-8", errors="ignore") as pgn_file:
        while True:
            headers = gamer.read_headers(pgn_file)
            if headers is None:
                break

            total_games += 1
            results[headers.get("Result", "*")] += 1
            if "White" in headers:
                players[headers["White"]] += 1
            if "Black" in headers:
                players[headers["Black"]] += 1

  
            eco = headers.get("ECO")
            opening = headers.get("Opening")
            if eco and opening:
                openings[f"{eco}: {opening}"] += 1
            elif eco or opening:
                openings[eco or opening] += 1

    
            if "Event" in headers:
                events.add(headers["Event"])

            for key in ("WhiteElo", "BlackElo"):
                val = headers.get(key)
                if val and val.isdigit():
                    elos.append(int(val))

    return {
        "total_games": total_games,
        "unique_events": len(events),
        "results": dict(results),
        "top_5_players": players.most_common(5),
        "top_5_openings": openings.most_common(5),
        "avg_elo": round(sum(elos) / len(elos), 1) if elos else None,
        "min_elo": min(elos) if elos else None,
        "max_elo": max(elos) if elos else None,
    }


summary = inspect_pgn_file("your_database.pgn")
for key, value in summary.items():
    print(f"{key}: {value}")

    