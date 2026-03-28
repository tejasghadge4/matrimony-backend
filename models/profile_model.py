from db.database import get_connection

def create_profile(user_id, age, gender, religion, city, bio):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO profiles (user_id, age, gender, religion, city, bio)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (user_id, age, gender, religion, city, bio))

    conn.commit()
    conn.close()
    
def update_profile(user_id, age, gender, religion, city, bio):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE profiles
    SET age=?, gender=?, religion=?, city=?, bio=?
    WHERE user_id=?
    """, (age, gender, religion, city, bio, user_id))

    conn.commit()
    conn.close()
    
def delete_profile(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM profiles WHERE user_id=?", (user_id,))

    conn.commit()
    conn.close()
    
def get_profiles(filters):
    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM profiles WHERE 1=1"
    params = []

    if filters.get("city"):
        query += " AND city=?"
        params.append(filters["city"])

    if filters.get("religion"):
        query += " AND religion=?"
        params.append(filters["religion"])

    if filters.get("age_min"):
        query += " AND age>=?"
        params.append(filters["age_min"])

    if filters.get("age_max"):
        query += " AND age<=?"
        params.append(filters["age_max"])

    page = filters.get("page", 1)
    limit = 5
    offset = (page - 1) * limit

    query += " LIMIT ? OFFSET ?"
    params.append(limit)
    params.append(offset)

    cursor.execute(query, params)
    data = cursor.fetchall()

    conn.close()
    return data

def get_profile_by_user_id(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM profiles WHERE user_id=?", (user_id,))
    data = cursor.fetchone()

    conn.close()
    return data