import aiosqlite
from pathlib import Path
from bot.prompts import DEFAULT_MODE

class Database():
    def __init__(self, db_path: str | Path = 'data/bot.db') -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    async def init(self) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            sql = '''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                mode TEXT NOT NULL,
                requests_count INTEGER NOT NULL DEFAULT 0
            )
            '''
            await db.execute(sql)
            await db.commit(    )

    async def get_user_mode(self, user_id: int) -> str:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('INSERT OR IGNORE INTO users (user_id, mode) VALUES (?, ?)', (user_id, DEFAULT_MODE))
            await db.commit()

            async with db.execute('SELECT mode FROM users WHERE user_id = ?', (user_id,)) as cursor:
                row = await cursor.fetchone()
                return row[0] if row else DEFAULT_MODE

    async def set_user_mode(self, user_id: int, mode: str) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            sql = '''
            INSERT INTO users (user_id, mode) VALUES (?, ?)
            ON CONFLICT(user_id) DO UPDATE SET mode = excluded.mode
            '''
            await db.execute(sql, (user_id, mode))
            await db.commit()

    async def increment(self, user_id: int) -> None:
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute('UPDATE users SET requests_count = requests_count + 1 WHERE user_id = ?', (user_id,))
            await db.commit()

db = Database()