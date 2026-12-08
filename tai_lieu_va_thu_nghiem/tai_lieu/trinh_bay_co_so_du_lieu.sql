-- Mo file nay trong tab Execute SQL cua DB Browser for SQLite.
-- Boi den tung cau lenh (den dau ;) roi bam nut chay cau lenh da chon.
-- Tat ca truy van duoi day chi doc du lieu.

-- 1. Xac nhan dang dung SQLite va hien thi duong dan database dang mo.
SELECT sqlite_version() AS phien_ban_SQLite;
PRAGMA database_list;

-- 2. Hien thi cau truc tao 6 bang, khoa chinh va khoa ngoai.
SELECT name AS ten_bang, sql AS cau_truc_bang
FROM sqlite_master
WHERE type = 'table' AND name NOT LIKE 'sqlite_%'
ORDER BY name;

-- 3. Thong ke so ban ghi hien tai (thay doi khi su dung ung dung).
SELECT 'projects' AS ten_bang, COUNT(*) AS so_ban_ghi FROM projects
UNION ALL SELECT 'surveys', COUNT(*) FROM surveys
UNION ALL SELECT 'images', COUNT(*) FROM images
UNION ALL SELECT 'events', COUNT(*) FROM events
UNION ALL SELECT 'exports', COUNT(*) FROM exports
UNION ALL SELECT 'export_items', COUNT(*) FROM export_items;

-- 4. Minh hoa quan he du an -> dot khao sat -> anh.
SELECT p.id AS ma_du_an, p.name AS du_an,
       s.id AS ma_dot, s.name AS dot_khao_sat, COUNT(i.id) AS so_anh
FROM projects AS p
LEFT JOIN surveys AS s ON s.project_id = p.id
LEFT JOIN images AS i ON i.survey_id = s.id
GROUP BY p.id, p.name, s.id, s.name
ORDER BY p.id, s.id;

-- 5. Hien thi thong tin anh thanh cac cot de doc (payload luu dang JSON).
SELECT i.id AS ma_anh, p.name AS du_an, s.name AS dot_khao_sat,
       json_extract(i.payload, '$.old_name') AS ten_anh_goc,
       json_extract(i.payload, '$.chainage') AS ly_trinh,
       json_extract(i.payload, '$.date') AS ngay,
       json_extract(i.payload, '$.lane') AS lan,
       json_extract(i.payload, '$.new_name') AS ten_du_kien,
       i.source_path AS duong_dan_anh
FROM images AS i
JOIN surveys AS s ON s.id = i.survey_id
JOIN projects AS p ON p.id = s.project_id
ORDER BY i.id DESC
LIMIT 20;

-- 6. Xem khoa ngoai va kiem tra cac lien ket trong database.
PRAGMA foreign_key_list(images);
PRAGMA foreign_key_list(export_items);
PRAGMA foreign_key_check;

-- 7. Lich su xu ly va ket qua xuat anh gan day.
SELECT id, image_id, occurred_at, action FROM events ORDER BY id DESC LIMIT 20;
SELECT e.id AS lan_xuat, e.survey_id, e.created_at, e.destination,
       x.image_id, x.requested_name, x.actual_path, x.status, x.error
FROM exports AS e
JOIN export_items AS x ON x.export_id = e.id
ORDER BY e.id DESC, x.id DESC
LIMIT 20;
