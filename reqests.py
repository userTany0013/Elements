... = await session.scalar(select(Class))
... = await session.scalars(select(Class))

... = await session.scalar(select(Class).where(Class.... == ...))
... = await session.scalars(select(Class).where(Class.... == ...))



session.add(Class(...=... , ...=...))
await session.commit()

obj = (Class(...=... , ...=...))
session.add(obj)
await session.commit()

await session.execute(update(Class).where(Class. ...==...).values(...=... , ...=...))
await session.commit()

await session.delete(await session.scalar(select(Class).where(Class. ...==...)))
await session.commit()