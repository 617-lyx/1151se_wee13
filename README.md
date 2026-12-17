# Aero 合併產品平台

依據講義第 19、20 頁建立的 Jack（產品展示）與 Merry（客戶詢價 + 共用後台）合併平台。
此版本刻意 **尚未使用 SPA**，也 **未使用美化 Skill**，並保留兩個明顯的 BUG 與非 SPA 缺點作為後續重構與除錯示範。

## 技術架構
- **Frontend**: 原生 HTML / CSS / JavaScript（多頁式 MPA：`index.html`、`inquiry.html`、`admin.html`，無 Build Step）
- **Backend**: Python / FastAPI（`Router -> Service -> Repository` 分層）
- **Database**: PostgreSQL（使用 `psycopg` 讀取 `.env` 中的 `DATABASE_URL`，可接本機 PostgreSQL 或雲端 Neon）

## 啟動方式
```powershell
cd "d:\My Files\NCNU\115-1\SE\vibe coding\aero-platform-mpa\backend"
uvicorn app.main:app --reload --port 8000
```
啟動後開啟瀏覽器前往：`http://127.0.0.1:8000/index.html`

預設共用帳號：
- `jack` / `aero123`（admin）
- `merry` / `aero123`（admin）
- `guest` / `guest123`（customer）


## 部署到 Vercel + Neon（雲端）
1. 把整個資料夾推上 GitHub（`.env` 已被 `.gitignore` 排除，不會上傳密碼）。
2. 到 Vercel → Add New Project → Import 這個 GitHub repo，Framework 選 **Other**，其他設定不用改（已由 `vercel.json` 設定）。
3. 在 Vercel 專案的 **Storage** 分頁建立 **Neon (Postgres)** 資料庫並連到此專案，Vercel 會自動加入 `DATABASE_URL` 環境變數。
4. 到 Deployments 按 **Redeploy**。第一次呼叫 API 時會自動執行 `database/schema.sql` 與 `seed.sql` 建表、塞初始資料。
5. 打開 `https://<專案名>.vercel.app/api/health`，看到 `"database_mode":"postgresql"` 就代表已連上雲端資料庫。

部署相關檔案：
- `api/index.py`：Vercel Python Function 入口，載入 `backend/app/main.py` 的 FastAPI app
- `vercel.json`：前端靜態檔由 `frontend/` 提供，`/api/*` 轉給 FastAPI
