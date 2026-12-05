import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'expense.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_all_records():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, type, amount, category, note, date FROM expense')
    records = cursor.fetchall()

    cursor.close()
    conn.close()

    return records

def add_record(record_type, amount, category, record_date, note):
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        insert_sql = """
            INSERT INTO expense (type, amount, category, date, note)
            VALUES (?, ?, ?, ?, ?)
        """
        cursor.execute(insert_sql, (record_type, amount, category, record_date, note))
        conn.commit()
        return True

    except Exception as e:
        if conn:
            conn.rollback()

        raise e

    finally:
        if cursor:
            cursor.close()

        if conn:
            conn.close()


def filter_records(category, start_date, end_date):
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "SELECT id, type, amount, category, note, date FROM expense WHERE 1=1 "
    params = []

    if category and category.strip():
        sql += "AND category = ?"
        params.append(category)

    if start_date and not end_date:
        sql += "AND date >= ?"
        params.append(start_date)

    if end_date and not start_date:
        sql += "AND date <= ?"
        params.append(end_date)

    if start_date and end_date:
        sql += "AND date BETWEEN ? AND ?"
        params.append(start_date)
        params.append(end_date)

    cursor.execute(sql, params)
    records = cursor.fetchall()
    cursor.close()
    conn.close()

    return records


def get_expense_by_category():
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT category, SUM(amount) as total
            FROM expense
            WHERE type = 'expense'
            GROUP BY category
        """)

        rows = cursor.fetchall()
        category_stats = []

        for row in rows:
            category_stats.append({
                "category": row["category"],
                "total": row["total"]
            })

    except Exception as e:
        print(f"Category stats error: {e}")
        category_stats = []

    finally:
        cursor.close()
        conn.close()

    return category_stats


def get_total_by_type(record_type, start_date=None, end_date=None):
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "SELECT SUM(amount) FROM expense WHERE type = ?"
    params = [record_type]

    if start_date:
        sql += " AND date >= ?"
        params.append(start_date)

    if end_date:
        sql += " AND date <= ?"
        params.append(end_date)

    cursor.execute(sql, params)
    total = cursor.fetchone()[0]
    if total is None:
        total = 0

    cursor.close()
    conn.close()

    return total


def delete_record_by_id(record_id):
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        delete_sql = "DELETE FROM expense WHERE id = ?"
        cursor.execute(delete_sql, (record_id,))
        
        conn.commit()
        return True

    except Exception as e:
        if conn:
            conn.rollback()
        raise e

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def get_record_by_id(record_id):
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        query_sql = "SELECT id, type, amount, category, note, date FROM expense WHERE id = ?"
        cursor.execute(query_sql, (record_id,))

        record = cursor.fetchone()
        return record

    except Exception as e:
        raise e

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def update_record_by_id(record_id, record_type, amount, category, record_date, note):
    conn = None
    cursor = None

    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        update_sql = """
            UPDATE expense
            SET type = ?, amount = ?, category = ?, date = ?, note = ?
            WHERE id = ?
        """
        cursor.execute(update_sql, (record_type, amount, category, record_date, note, record_id))
        conn.commit()

        return True

    except Exception as e:
        if conn:
            conn.rollback()
        raise e

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()