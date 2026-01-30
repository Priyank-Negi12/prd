# Campus Scheduler
A beginner-friendly console application for booking campus rooms/labs. Faculty get priority booking over students. Supports waitlists and cancellations.
## Features
- ✅ Add users (Faculty/Student with priority)
- ✅ Add resources (rooms/labs)  
- ✅ Priority booking queue (Faculty first)
- ✅ Overlap detection
- ✅ Waitlist management
- ✅ Booking cancellation with waitlist promotion
- ✅ Save/Load state (JSON)
- ✅ List all data
## Quick Start
1. `python campus_scheduler.py`
2. Add users: `1` → Enter Faculty/Student
3. Add resources: `2` → Enter room name  
4. Book: `3` → Enter user_id, res_id, times
5. View: `5-8`
6. Save: `9`
## Time Format
2026-01-30T10:00
YYYY-MM-DDTHH:MM
## Data Flow
User Request → Priority Queue → Check Overlap → Book or Waitlist
Cancel → Remove → Promote Waitlist → Retry Queue
## Storage
- `users.json` - All users and roles
- Auto-generates IDs: `user_001`, `res_001`, `book_001`
## Priority Rules
1. **Faculty** (priority 1) > **Student** (priority 2)
2. Earlier request time
3. Alphabetical user_id
## Tech Stack
- Python 3.8+
- `heapq` for priority queue
- `datetime` for time handling  
- `json` for persistence
## Example Usage
Add User → user_001 (Faculty)
Add Resource → res_001 (Lab A)
Request Booking → user_001 + res_001 + 10:00-11:00 → ✅ Booked
Student tries same time → ⏳ Waitlisted
Faculty cancels → Student auto-promoted

