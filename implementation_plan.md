# BigQuery Release Notes App — Implementation Plan

## Architecture
- **Backend:** Python Flask (ตาม Codelab)
- **Frontend:** Vanilla HTML + CSS + JS
- **Port:** 8520 (กันชนกับระบบอื่นๆ)

## Components
1. `app.py` — Flask backend, fetch RSS, parse XML
2. `templates/index.html` — UI แสดง release notes
3. `static/style.css` — Styling

## Features
- ✅ Fetch RSS BigQuery Release Notes
- ✅ แสดงรายการ release note (title, date, content)
- ✅ ปุ่ม Refresh + Spinner animation
- ✅ ปุ่ม Tweet per item (Twitter intent URL)
- ✅ Mobile responsive

## Data Flow
1. User คลิก Refresh → Flask GET /refresh
2. Flask fetch XML → parse entries → return JSON
3. JS render cards บน browser
4. คลิก Tweet → เปิด Twitter intent URL แท็บใหม่

## Verification
1. `python3 app.py` → localhost:8520
2. รายการ release notes แสดงผล
3. คลิก Refresh → spinner → โหลดใหม่
4. คลิก Tweet → เปิด Twitter
