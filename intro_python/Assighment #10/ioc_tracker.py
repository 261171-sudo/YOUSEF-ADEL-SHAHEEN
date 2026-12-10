# ioc_tracker.py
# Track indicators of compromise (IOCs) in a login log.
ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


# Step 1
def failed_events():
    """Return a list of the FAILED tuples in LOG."""
    return [event for event in LOG if event[1] == "FAILED"]


# Step 2
def count_by_ip(events):
    """Return a dictionary: IP address -> number of events."""
    counts = {}
    for _, _, _, ip in events:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


# Step 3
def users_of(events):
    """Return the set of user names in events."""
    return {event[2] for event in events}


# Step 4
def group_by_user(events):
    """Return a dictionary: user -> list of IP addresses."""
    grouped = {}
    for _, _, user, ip in events:
        grouped.setdefault(user, []).append(ip)
    return grouped


# Step 5
def top_ip(counts):
    """Return a tuple (ip, count) with the largest count."""
    if not counts:
        return None
    best_ip = max(counts, key=lambda ip: counts[ip])
    return (best_ip, counts[best_ip])


# Step 6
def show_summary():
    """display the numbers of events, failures, IPs, and users."""
    failures = failed_events()
    unique_ips = {event[3] for event in LOG}
    failed_users = sorted(users_of(failures))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failures)}")
    print(f"Unique IPs: {len(unique_ips)}")
    print(f"Users with failures: {', '.join(failed_users)}")


# Step 7
def show_counts():
    """display the failures of each IP and the top IP."""
    ip_failures = count_by_ip(failed_events())
    for ip in sorted(ip_failures):
        count = ip_failures[ip]
        alert = " ALERT" if count >= ALERT_LIMIT else ""
        print(f"{ip}: {count}{alert}")
    best = top_ip(ip_failures)
    if best:
        print(f"Top: {best[0]} ({best[1]})")


# Step 8
def show_user(user):
    """display the failures of one user and the IPs used."""
    user_failures = [event for event in failed_events() if event[2] == user]
    ips = []
    for _, _, _, ip in user_failures:
        if ip not in ips:
            ips.append(ip)
    print(f"{user}: {len(user_failures)} failures from {', '.join(ips)}")


# Step 9
def show_blocked():
    """display the block-listed IPs that appear in LOG."""
    seen_ips = {event[3] for event in LOG}
    matched = sorted(BLOCKLIST & seen_ips)
    print(f"Block-listed IPs seen: {', '.join(matched)}")


# Step 10
def watch(ip):
    """add ip to the watchlist and display how often it appears."""
    watchlist.add(ip)
    total_appearances = sum(1 for event in LOG if event[3] == ip)
    print(f"Watching {ip}: {total_appearances} events")
    print(f"Watchlist: {', '.join(sorted(watchlist))}")


# Step 11
def show_menu():
    """Display the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


# MAIN PROGRAM: already written. It works once every step is done.
show_menu()
choice = input("Choice: ").strip().lower()
while choice != "q":
    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        show_user(input("User: ").strip().lower())
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        watch(input("IP: ").strip())
    else:
        print("unknown choice.")
    choice = input("Choice: ").strip().lower()
print("Bey.")