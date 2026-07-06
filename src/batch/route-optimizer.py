# 配送ルート最適化バッチ - statement_timeout追加
import psycopg2

DB_CONFIG = {
    "host": "logistics-db-primary.internal",
    "port": 5432,
    "dbname": "logistics",
    "options": "-c statement_timeout=30000"  # 30s timeout追加
}

def optimize_routes():
    """日次配送ルート最適化ジョブ"""
    conn = psycopg2.connect(**DB_CONFIG)
    conn.set_session(idle_in_transaction_session_timeout=60000)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM delivery_routes WHERE status = 'pending'")
    routes = cursor.fetchall()
    # ... route optimization logic
    conn.close()
