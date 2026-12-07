
import os

import httpx
from dotenv import load_dotenv
from dataclasses import dataclass, field
from sqlalchemy import create_engine
from sqlalchemy.engine import URL, Engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import Session
from collections.abc import Generator
import functools

load_dotenv()


MARKLOGIC_BASE_URL = os.getenv("MARKLOGIC_BASE_URL")
MARKLOGIC_USERNAME = os.getenv("MARKLOGIC_USERNAME")
MARKLOGIC_PASSWORD = os.getenv("MARKLOGIC_PASSWORD")

MYSQL_HOST = os.getenv("MYSQL_HOST")
MYSQL_PORT = os.getenv("MYSQL_PORT", 3306)
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE")
MYSQL_USERNAME = os.getenv("MYSQL_USERNAME")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")


@dataclass(frozen=True)
class MYSQLConfig:
    host: str
    port: int
    database: str
    user: str
    password: str = field(repr=False)


def get_marklogic_client():
    if not all([
        MARKLOGIC_BASE_URL,
        MARKLOGIC_USERNAME,
        MARKLOGIC_PASSWORD
    ]):
        raise RuntimeError("MarkLogic configuration is missing")

    with httpx.Client(
        base_url=MARKLOGIC_BASE_URL,
        auth=httpx.DigestAuth(
            MARKLOGIC_USERNAME,
            MARKLOGIC_PASSWORD
        ),
        timeout=10.0
    ) as client:
        yield client


def get_validated_mysql_configuration() -> MYSQLConfig:
    try:
        port = int(MYSQL_PORT)
    except ValueError as e:
        raise RuntimeError("Invalid mysql port") from e

    if not (1 <= port <= 65535):
        raise RuntimeError("MySQL port must be between 1 and 65535")

    if not all([
        MYSQL_HOST,
        MYSQL_DATABASE,
        MYSQL_USERNAME,
        MYSQL_PASSWORD
    ]):
        raise RuntimeError("MYSQL configuration is missing")

    return MYSQLConfig(host=MYSQL_HOST, port=port, database=MYSQL_DATABASE, user=MYSQL_USERNAME, password=MYSQL_PASSWORD)


@functools.cache
def get_mysql_engine() -> Engine:
    mysqlconfig = get_validated_mysql_configuration()
    url_obj = URL.create(
        "mysql+mysqlconnector",
        username=mysqlconfig.user,
        password=mysqlconfig.password,
        host=mysqlconfig.host,
        port=mysqlconfig.port,
        database=mysqlconfig.database
    )

    engine = create_engine(url_obj)

    return engine


@functools.cache
def get_mysql_session_factory() -> sessionmaker[Session]:
    engine = get_mysql_engine()
    session_factory = sessionmaker(engine)

    return session_factory


def get_mysql_session() -> Generator[Session, None, None]:
    session_factory = get_mysql_session_factory()
    with session_factory() as session:
        yield session
