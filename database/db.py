import aiosqlite


DB_NAME = 'users.db'

async def init_db():
    async with aiosqlite.connect('users.db') as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                         user_id INTEGER PRIMARY KEY)
                         """)
        await db.commit()

async def add_users(user_id):
    async with aiosqlite.connect('users.db') as db:
        await db.execute("""
            INSERT OR IGNORE INTO users (user_id)
            VALUES (?)""", (user_id,))
        await db.commit()

async def get_users():
    async with aiosqlite.connect('users.db') as db:
        cursor = await db.execute("SELECT user_id FROM users")
        result = await cursor.fetchall()
        return [row[0] for row in result]