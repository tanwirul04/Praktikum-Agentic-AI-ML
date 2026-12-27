import os
from datetime import date, timedelta
from pathlib import Path

os.environ["DATABASE_PATH"] = "data/uji.db"   # database khusus uji
Path("data/uji.db").unlink(missing_ok=True)   # mulai dari data bersih

from app.db.seed import seed_db
from app.agent.graph import _dispatch_tool
from app.observability.tracer import ExecutionTracer
from app.services import library_service as s

seed_db()


# panggil tool langsung, tanpa AI
def uji(label, tool, args):
    t = ExecutionTracer("uji")
    r = _dispatch_tool(tool, args, {"thread_id": "uji"}, t)[0]
    print(label, "->", r.get("status") or r.get("error"),
          "| replay:", r.get("idempotent_replay"), "| retry:", t.retries_count)
    return r


besok = (date.today() + timedelta(days=1)).isoformat()
jauh = (date.today() + timedelta(days=10)).isoformat()
pinjam = '{"nim":"2301001","book_id":"BK-001"}'
ruang = '{"nim":"2301001","room_id":"%s","booking_date":"%s","start_hour":%d,"end_hour":%d,"attendees":4,"purpose":"rapat"}'

uji("A pinjam", "borrow_book", pinjam)
uji("A diulang", "borrow_book", pinjam)
print("Stok BK-001:", s.search_books("BK-001")[0]["available_copies"])
uji("B stok habis", "borrow_book", '{"nim":"2301001","book_id":"BK-003"}')
uji("C bentrok", "book_meeting_room", ruang % ("RM-B", besok, 13, 15))
d = uji("D 3 jam", "book_meeting_room", ruang % ("RM-C", besok, 9, 12))
print("Disetujui:", s.resolve_pending_approval(d["approval_id"], True)["status"])
n = uji("D Nadia", "borrow_book", '{"nim":"2301002","book_id":"BK-001"}')
print("Ditolak:", s.resolve_pending_approval(n["approval_id"], False)["status"])
uji("3.3 H+10", "book_meeting_room", ruang % ("RM-A", jauh, 9, 11))
s.set_fault("catalog_api", True)
uji("3.4 gangguan", "search_books", '{"query":"Clean Code"}')