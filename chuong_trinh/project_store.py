"""SQLite persistence for survey images and immutable processing/export history."""
import json
import os
import re
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def location_key(chainage, lane):
    match = re.fullmatch(r"(?:km)?\s*(\d+)\s*[+\-]\s*(\d{1,3})", chainage.strip(), re.I)
    lane = re.sub(r"\s+", "", lane).upper()
    if not match or not lane or lane in ("LX", "—"):
        return None
    return (int(match[1]) * 1000 + int(match[2]), lane)


class ProjectStore:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.connect() as db:
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version > 1:
                raise RuntimeError("Cơ sở dữ liệu thuộc phiên bản ứng dụng mới hơn.")
            db.executescript('''
                CREATE TABLE IF NOT EXISTS projects (
                    id INTEGER PRIMARY KEY, name TEXT NOT NULL, created_at TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS surveys (
                    id INTEGER PRIMARY KEY, project_id INTEGER NOT NULL REFERENCES projects(id),
                    name TEXT NOT NULL, created_at TEXT NOT NULL, settings TEXT NOT NULL DEFAULT '{}',
                    UNIQUE(project_id, name));
                CREATE TABLE IF NOT EXISTS images (
                    id INTEGER PRIMARY KEY, survey_id INTEGER NOT NULL REFERENCES surveys(id),
                    source_path TEXT NOT NULL, payload TEXT NOT NULL, updated_at TEXT NOT NULL,
                    UNIQUE(survey_id, source_path));
                CREATE TABLE IF NOT EXISTS events (
                    id INTEGER PRIMARY KEY, image_id INTEGER NOT NULL REFERENCES images(id),
                    occurred_at TEXT NOT NULL, action TEXT NOT NULL, snapshot TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS exports (
                    id INTEGER PRIMARY KEY, survey_id INTEGER NOT NULL REFERENCES surveys(id),
                    created_at TEXT NOT NULL, destination TEXT NOT NULL);
                CREATE TABLE IF NOT EXISTS export_items (
                    id INTEGER PRIMARY KEY, export_id INTEGER NOT NULL REFERENCES exports(id),
                    image_id INTEGER NOT NULL REFERENCES images(id), snapshot TEXT NOT NULL,
                    requested_name TEXT NOT NULL, actual_path TEXT, status TEXT NOT NULL,
                    error TEXT, updated_at TEXT NOT NULL);
                CREATE INDEX IF NOT EXISTS events_image ON events(image_id);
                CREATE INDEX IF NOT EXISTS exports_survey ON exports(survey_id);
                CREATE INDEX IF NOT EXISTS export_items_image ON export_items(image_id);
                PRAGMA user_version = 1;
            ''')

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=10)
        db.row_factory = sqlite3.Row
        db.execute("PRAGMA foreign_keys = ON")
        try:
            with db:
                yield db
        finally:
            db.close()

    def projects(self):
        with self.connect() as db:
            return [dict(r) for r in db.execute("SELECT * FROM projects ORDER BY id DESC")]

    def create_project(self, name):
        if not name.strip():
            raise ValueError("Tên dự án không được để trống.")
        with self.connect() as db:
            return db.execute("INSERT INTO projects(name, created_at) VALUES (?, ?)",
                              (name.strip(), timestamp())).lastrowid

    def surveys(self, project_id):
        with self.connect() as db:
            return [dict(r) for r in db.execute(
                "SELECT * FROM surveys WHERE project_id=? ORDER BY id DESC", (project_id,))]

    def create_survey(self, project_id, name):
        if not name.strip():
            raise ValueError("Tên đợt khảo sát không được để trống.")
        with self.connect() as db:
            return db.execute("INSERT INTO surveys(project_id,name,created_at) VALUES (?,?,?)",
                              (project_id, name.strip(), timestamp())).lastrowid

    def survey(self, survey_id):
        with self.connect() as db:
            row = db.execute('''SELECT s.*, p.name AS project_name FROM surveys s
                                JOIN projects p ON p.id=s.project_id WHERE s.id=?''', (survey_id,)).fetchone()
            if row is None:
                raise ValueError("Không tìm thấy đợt khảo sát.")
            return dict(row)

    def save_settings(self, survey_id, settings):
        with self.connect() as db:
            db.execute("UPDATE surveys SET settings=? WHERE id=?",
                       (json.dumps(settings, ensure_ascii=False), survey_id))

    def save_images(self, survey_id, records, action="Chỉnh sửa"):
        ids = []
        with self.connect() as db:
            for record in records:
                path = os.path.normcase(os.path.abspath(record["img_path"]))
                payload = json.dumps(record, ensure_ascii=False, sort_keys=True)
                old = db.execute("SELECT id,payload FROM images WHERE survey_id=? AND source_path=?",
                                 (survey_id, path)).fetchone()
                if old:
                    image_id = old["id"]
                    if old["payload"] == payload:
                        ids.append(image_id)
                        continue
                    db.execute("UPDATE images SET payload=?, updated_at=? WHERE id=?",
                               (payload, timestamp(), image_id))
                else:
                    image_id = db.execute(
                        "INSERT INTO images(survey_id,source_path,payload,updated_at) VALUES (?,?,?,?)",
                        (survey_id, path, payload, timestamp())).lastrowid
                db.execute("INSERT INTO events(image_id,occurred_at,action,snapshot) VALUES (?,?,?,?)",
                           (image_id, timestamp(), action if old else "Ghi nhận ảnh", payload))
                ids.append(image_id)
        return ids

    def images(self, survey_id):
        with self.connect() as db:
            return [dict(json.loads(r["payload"]), image_id=r["id"]) for r in db.execute(
                "SELECT id,payload FROM images WHERE survey_id=? ORDER BY id", (survey_id,))]

    def begin_export(self, survey_id, destination, items):
        """Commit pending records before touching the filesystem; interrupted work stays visible."""
        with self.connect() as db:
            export_id = db.execute("INSERT INTO exports(survey_id,created_at,destination) VALUES (?,?,?)",
                                   (survey_id, timestamp(), destination)).lastrowid
            item_ids = []
            for image_id, name in items:
                row = db.execute("SELECT payload FROM images WHERE id=? AND survey_id=?",
                                 (image_id, survey_id)).fetchone()
                if row is None:
                    raise ValueError("Ảnh không thuộc đợt khảo sát đang xuất.")
                item_ids.append(db.execute('''INSERT INTO export_items
                    (export_id,image_id,snapshot,requested_name,status,updated_at) VALUES (?,?,?,?,?,?)''',
                    (export_id, image_id, row[0], name, "Chưa xác nhận", timestamp())).lastrowid)
            return item_ids

    def finish_item(self, item_id, success, result):
        with self.connect() as db:
            db.execute("UPDATE export_items SET status=?, actual_path=?, error=?, updated_at=? WHERE id=?",
                       ("Thành công" if success else "Thất bại", result if success else None,
                        None if success else result, timestamp(), item_id))

    def history(self, survey_id):
        with self.connect() as db:
            return [dict(r) for r in db.execute('''SELECT e.id AS export_id, e.created_at,
                e.destination, i.* FROM exports e JOIN export_items i ON i.export_id=e.id
                WHERE e.survey_id=? ORDER BY i.id DESC''', (survey_id,))]

    def events(self, survey_id):
        with self.connect() as db:
            return [dict(r) for r in db.execute('''SELECT e.* FROM events e JOIN images i ON i.id=e.image_id
                WHERE i.survey_id=? ORDER BY e.id''', (survey_id,))]

    def inventory(self, survey_id):
        images = self.images(survey_id)
        exported = {}
        for item in self.history(survey_id):
            if item["status"] == "Thành công" and os.path.isfile(item["actual_path"] or ""):
                exported.setdefault(item["image_id"], item["actual_path"])
        for row in images:
            row["source_exists"] = os.path.isfile(row["img_path"])
            row["available_path"] = row["img_path"] if row["source_exists"] else exported.get(row["image_id"], "")
        return images

    def compare(self, survey_id, reference_id):
        current, previous = self.survey(survey_id), self.survey(reference_id)
        if survey_id == reference_id or current["project_id"] != previous["project_id"]:
            raise ValueError("Chọn hai đợt khác nhau thuộc cùng dự án.")
        groups = []
        excluded = []
        for sid in (reference_id, survey_id):
            counts, unknown = {}, 0
            for row in self.inventory(sid):
                key = location_key(row["chainage"], row["lane"])
                if key is None:
                    unknown += 1
                    continue
                value = counts.setdefault(key, [0, 0])
                value[0] += 1
                value[1] += bool(row["available_path"])
            groups.append(counts)
            excluded.append(unknown)
        result = []
        for km, lane in sorted(set(groups[0]) | set(groups[1])):
            old, now = groups[0].get((km, lane), [0, 0]), groups[1].get((km, lane), [0, 0])
            status = ("Vị trí mới" if old[0] == 0 else "Chưa có ảnh đợt này" if now[0] == 0
                      else "Ít ảnh hơn" if now[0] < old[0] else "Nhiều ảnh hơn" if now[0] > old[0]
                      else "Bằng số lượng")
            result.append([f"km{km // 1000}+{km % 1000:03d}", lane, *old, *now,
                           max(0, old[0] - now[0]), max(0, old[0] - now[1]), status])
        return result, excluded
