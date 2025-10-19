from database import get_connection
import asyncio



async def main():
    async with get_connection() as conn:
        await conn.execute(
            """
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(100),
            email VARCHAR(100) NOT NULL UNIQUE,
            password VARCHAR(100) NOT NULL
        );

        CREATE TABLE IF NOT EXISTS product (
            id SERIAL PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            description VARCHAR(100),
            price INT,
            user_id INT REFERENCES users(id) ON DELETE CASCADE
        )    
    """
    )
    print('Tables created')



asyncio.run(main())