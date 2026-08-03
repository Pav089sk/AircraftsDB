from src.db_manager import DBManager

from src.utils import config_for_db, create_db, create_tables, adding_data

db_name = 'aeroplanes'
# create_db(db_name)
# create_tables(db_name)
adding_data(db_name)