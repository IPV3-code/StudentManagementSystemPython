import app.dependencies
from importlib import reload
import pytest
from dotenv import load_dotenv
import dotenv


def test_marklogic_configuration(monkeypatch):
    try:
        with monkeypatch.context() as m:
            m.setenv("DATABASE_TYPE", "marklogic")
            reload(app.dependencies)
            assert app.dependencies.DATABASE_TYPE == "marklogic"
            assert app.dependencies.get_student_repository is app.dependencies.get_student_marklogic_repository
    finally:
        reload(app.dependencies)


def test_mysql_configuration(monkeypatch):
    try:
        with monkeypatch.context() as m:
            m.setenv("DATABASE_TYPE", "mysql")
            reload(app.dependencies)
            assert app.dependencies.DATABASE_TYPE == "mysql"
            assert app.dependencies.get_student_repository is app.dependencies.get_student_mysql_repository
    finally:
        reload(app.dependencies)


def test_invalid_database_configuration(monkeypatch):
    try:
        with monkeypatch.context() as m:
            m.setenv("DATABASE_TYPE", "invalid")
            with pytest.raises(RuntimeError, match="Invalid Database Type"):
                reload(app.dependencies)
    finally:
        reload(app.dependencies)


def test_missing_database_configuration(monkeypatch):
    try:
        with monkeypatch.context() as m:
            m.delenv("DATABASE_TYPE", raising=False)
            m.setattr(dotenv, "load_dotenv", lambda: None)
            with pytest.raises(RuntimeError, match="Invalid Database Type"):
                reload(app.dependencies)
    finally:
        reload(app.dependencies)
