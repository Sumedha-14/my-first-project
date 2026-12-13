import sqlite3


DATABASE = '../dataset/scan_history.db'


def connect_database():

    connection = sqlite3.connect(DATABASE)

    return connection


def create_table():

    connection = connect_database()

    cursor = connection.cursor()

    cursor.execute(

        '''

        CREATE TABLE IF NOT EXISTS scans (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            filename TEXT,

            result TEXT

        )

        '''

    )

    connection.commit()

    connection.close()