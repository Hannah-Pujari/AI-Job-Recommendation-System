
from database import create_tables, get_jobs


def test_database_initializes():

    create_tables()

    assert isinstance(get_jobs(), list)
