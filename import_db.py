import os
import MySQLdb

# Database config
DB_CONFIG = {
    'user': 'root',
    'password': '',
    'host': '127.0.0.1',
    'database': 'bloodlink',
}

def import_sql(filename):
    print(f"Connecting to database...")
    try:
        conn = MySQLdb.connect(**DB_CONFIG)
        cursor = conn.cursor()
    except Exception as e:
        print(f"Error connecting: {e}")
        return

    print(f"Reading {filename}...")
    with open(filename, 'r', encoding='utf-8') as f:
        sql = f.read()

    # Split by semicolon, but this is naive. 
    # However for standard dumps without stored procs it usually works.
    # phpMyAdmin dumps are usually standard.
    statements = sql.split(';')

    print(f"Executing {len(statements)} statements...")
    count = 0
    for statement in statements:
        if statement.strip():
            try:
                cursor.execute(statement)
                count += 1
            except Exception as e:
                print(f"Error executing statement: {statement[:50]}... -> {e}")
    
    conn.commit()
    conn.close()
    print(f"Done. Executed {count} statements.")

if __name__ == '__main__':
    import_sql('bloodlink (1).sql')
