from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker
from sqlalchemy import func, select

from domain.category import Category
from domain.user import User, UserRole
from domain.place import Place



# Peuple la base de données au démarrage si elle est vide, pour disposer de
# données exploitables dès le premier `docker compose up`.

async def seed(session_factory: async_sessionmaker[AsyncSession]) -> None:
    await _seed_categories(session_factory)
    await _seed_users(session_factory)
    await _seed_places(session_factory)


async def _seed_categories(session_factory: async_sessionmaker[AsyncSession]) -> None:
    async with session_factory() as session:
            count = await session.execute(select(func.count()).select_from(Category))
            already_seeded = count.scalar_one() > 0

            if already_seeded:
             return

    
            session.add_all([Category(name="Bibliothèque", icon="icon-library"), 
                    Category(name="Salle", icon="school"),
                      Category(name="Universitaire", icon="student"),
                      Category(name="Cafe", icon="local_cafe"),
                      Category(name="Tiers-lieu", icon="groups"),
                      Category(name="Exterieur", icon="park")])

            await session.commit()



async def _seed_users(session_factory: async_sessionmaker[AsyncSession]) -> None:
    async with session_factory() as session:


        count = await session.execute(select(func.count()).select_from(User))
        already_seeded = count.scalar_one() > 0

        if already_seeded:
            return


        session.add_all(
                        [ 
                            User.register(nickname = "moderator", email = "moderator@topspot.dev",
                            plain_password = "moderator-demo-pwd", role = UserRole.moderator),

                            User.register(nickname = "contributor", email = "contributor@topspot.dev",
                            plain_password = "contributor-demo-pwd", role = UserRole.contributor)
                        ]
                    )

        await session.commit() 
                   

async def _seed_places(session_factory: async_sessionmaker[AsyncSession]) -> None:
    async with session_factory() as session:
        count = await session.execute(select(func.count()).select_from(Place))
        already_seeded = count.scalar_one() > 0

        if already_seeded:
            return

        author = await session.scalar(
            select(User).where(User.email == "contributor@topspot.dev")
        )
        library = await session.scalar(
            select(Category).where(Category.name == "Bibliothèque")
        )
        cafe = await session.scalar(
            select(Category).where(Category.name == "Cafe")
        )


        if author is None or library is None or cafe is None:
            return
        

        session.add_all(
            [
                Place(
                    name="BU Lettres et Sciences Humaines",
                    tips="Calme en semaine, souvent complet en période de révisions.",
                    photo_path="seed-bu-lettres.jpg",
                    latitude=48.6625,
                    longitude=6.1721,
                    has_wifi=True,
                    has_power_outlets=True,
                    author=author,
                    category=library,
                ),
                Place(
                    name="Café des Artistes",
                    tips="Petites tables, prises limitées aux tables du fond.",
                    photo_path="seed-cafe-des-artistes.jpg",
                    latitude=48.6937,
                    longitude=6.1834,
                    has_wifi=True,
                    has_power_outlets=False,
                    author=author,
                    category=cafe,
                ),
            ]
        )

        await session.commit()

#func es un objeto especial de SQLAlchemy que sirve para llamar a funciones propias de sql desde py, lo traduce directamente