# GENSET Starter Kit v0.1
**Good Enough for Now / Save Enough to Try**

A lightweight Enterprise Architecture scaffold using **Notion + SQLite + Datasette**.

---

## 🚀 Quickstart

### 1. Clone
```bash
git clone https://github.com/YOURNAME/genset-starter.git
cd genset-starter
```

### 2. Configure
- Create a Notion integration, copy API key.
- Share your Capabilities database with that integration.
- Edit `sync.py` → set `NOTION_API_KEY` + your DB ID(s).

### 3. Run
```bash
make init
make run
```

Visit: [http://127.0.0.1:8001](http://127.0.0.1:8001) to explore.

---

## 🛠️ Extending
- Add `sync_processes()`, `sync_applications()`, etc.
- Extend schema with more relations.
- Add dashboards in Datasette.

---

## 📜 License
MIT
