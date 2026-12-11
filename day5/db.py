## Python <---------<DBModule>--------> Database
#
# Developement steps:
# ---------------------
#   1. import <DB-Module>
#   2. <DB-Module>.connect(<db-connection params>) ->connection_object
#   3. connection_object.cursor() ->statement_object
#   4. statement_object.execute(SQL)
#   ..
#   5. connection_object.commit()
#   6. connection_object.close()
# --------------------------------------------------
import sqlite3
sqlite3.connect('products.db')
conn = sqlite3.connect('products.db')
sth = conn.cursor()
sth.execute("create table product(pid INT,pname TEXT,pcost INT)")