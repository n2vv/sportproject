def race_winners(times_ms):
    if not times_ms:
        return []
    best_time = min(times_ms.values())
    return [bib for bib, time_ms in times_ms.items() if time_ms == best_time]


if __name__ == "__main__":
    times_ms = {7: 13420, 12: 13180, 18: 13180}
    print("Стартовые номера победителей:", *race_winners(times_ms))
