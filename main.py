# campus_scheduler.py - Campus Booking System
import json
from datetime import datetime
import heapq

users = {}
resources = {}
bookings = {}
resource_bookings = {}
waiting_requests = {}

def parse_time(time_str):
    return datetime.fromisoformat(time_str.replace(' ', 'T'))

def add_user():
    role = input("Enter role (Faculty or Student): ").strip().title()
    if role not in ['Faculty', 'Student']:
        print("❌ Must be Faculty or Student!")
        return
    user_id = f"user_{len(users) + 1:03d}"
    priority = 1 if role == 'Faculty' else 2
    users[user_id] = {'role': role, 'priority': priority}
    print(f"✅ Added {role}: {user_id}")

def add_resource():
    name = input("Enter resource name (e.g., Lab A): ").strip()
    res_id = f"res_{len(resources) + 1:03d}"
    resources[res_id] = {'name': name}
    resource_bookings[res_id] = []
    waiting_requests[res_id] = []
    print(f"✅ Added '{name}': {res_id}")

def has_overlap(resource_id, new_start, new_end):
    for booking in resource_bookings.get(resource_id, []):
        b_start = parse_time(booking['start'])
        b_end = parse_time(booking['end'])
        if max(b_start, new_start) < min(b_end, new_end):
            return True
    return False

def request_booking():
    user_id = input("Your user ID: ").strip()
    res_id = input("Resource ID: ").strip()
    start_str = input("Start time (YYYY-MM-DDTHH:MM, e.g., 2026-01-30T10:00): ").strip()
    end_str = input("End time (same format): ").strip()

    if user_id not in users or res_id not in resources:
        print("❌ User or Resource not found!")
        return
    try:
        start = parse_time(start_str)
        end = parse_time(end_str)
        if start >= end:
            print("❌ Start must be before end!")
            return
    except:
        print("❌ Bad time format! Use 2026-01-30T10:00")
        return

    now = datetime.now()
    priority_key = (users[user_id]['priority'], now, user_id, res_id)
    request = {'user_id': user_id, 'res_id': res_id, 'start': start_str, 'end': end_str, 'key': priority_key}
    
    if 'heap' not in globals():
        globals()['heap'] = []
    heapq.heappush(globals()['heap'], (priority_key, request))
    print("📥 Request added to priority queue. Checking now...")
    process_requests()

def process_requests():
    heap = globals().get('heap', [])
    while heap:
        prio, req = heapq.heappop(heap)
        if has_overlap(req['res_id'], parse_time(req['start']), parse_time(req['end'])):
            waiting_requests[req['res_id']].append(req)
            print("⏳ Waitlisted!")
            globals()['heap'] = heap
            return
        
        booking_id = f"book_{len(bookings) + 1:03d}"
        bookings[booking_id] = {'user_id': req['user_id'], 'resource_id': req['res_id'],
                                'start': req['start'], 'end': req['end']}
        resource_bookings[req['res_id']].append(bookings[booking_id])
        print(f"✅ Booked {booking_id}: {req['user_id']} on {resources[req['res_id']]['name']}")
        globals()['heap'] = heap

def cancel_booking():
    bid = input("Booking ID to cancel: ").strip()
    if bid not in bookings:
        print("❌ Booking not found!")
        return
    b = bookings.pop(bid)
    res_id = b['resource_id']
    resource_bookings[res_id].remove(b)
    print("❌ Cancelled. Checking waitlist...")
    promote_waiting(res_id)

def promote_waiting(res_id):
    waits = waiting_requests.get(res_id, [])
    for i, req in enumerate(waits):
        if not has_overlap(res_id, parse_time(req['start']), parse_time(req['end'])):
            del waits[i]
            waiting_requests[res_id] = waits
            if 'heap' not in globals():
                globals()['heap'] = []
            globals()['heap'] = globals()['heap'] + [(req['key'], req)]
            process_requests()
            return
    print("No one can be promoted yet.")

def list_users():
    print("\n👥 Users:")
    for uid, info in users.items():
        print(f"  {uid}: {info['role']}")

def list_resources():
    print("\n🏛️ Resources:")
    for rid, info in resources.items():
        print(f"  {rid}: {info['name']}")

def list_bookings():
    print("\n📅 Current Bookings:")
    for rid, bs in resource_bookings.items():
        print(f"\n  {resources[rid]['name']} ({rid}):")
        for b in sorted(bs, key=lambda x: parse_time(x['start'])):
            bid = next(k for k, v in bookings.items() if v == b)
            print(f"    {bid}: {b['user_id']} {b['start']} to {b['end']}")

def list_waiting():
    print("\n⏳ Waiting List:")
    for rid, ws in waiting_requests.items():
        if ws:
            print(f"\n  {resources[rid]['name']} ({rid}):")
            for req in ws:
                print(f"    {req['user_id']} {req['start']} to {req['end']}")

def save_load(action):
    fname = input("Filename (e.g., state.json): ").strip()
    if action == 'save':
        state = {'users': users, 'resources': resources, 'bookings': bookings,
                 'resource_bookings': resource_bookings, 'waiting_requests': waiting_requests}
        with open(fname, 'w') as f:
            json.dump(state, f, default=str)
        print(f"💾 Saved to {fname}")
    else:
        try:
            with open(fname, 'r') as f:
                state = json.load(f)
            globals().update(state)
            print(f"📂 Loaded {fname}")
        except:
            print("❌ Load failed!")

def main():
    while True:
        print("\n=== Campus Scheduler ===")
        print("1. Add User    2. Add Resource    3. Request Booking")
        print("4. Cancel      5. List Users      6. List Resources")
        print("7. List Bookings 8. List Waiting  9. Save    10. Load")
        print("0. Quit")
        choice = input("Choose: ").strip()
        if choice == '1': add_user()
        elif choice == '2': add_resource()
        elif choice == '3': request_booking()
        elif choice == '4': cancel_booking()
        elif choice == '5': list_users()
        elif choice == '6': list_resources()
        elif choice == '7': list_bookings()
        elif choice == '8': list_waiting()
        elif choice == '9': save_load('save')
        elif choice == '10': save_load('load')
        elif choice == '0': print("👋 Bye!"); break
        else: print("❌ Invalid choice!")

if __name__ == '__main__':
    main()
