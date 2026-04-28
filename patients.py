from database import connect


def create_patient(name, document, age, phone, eps):
    conn = connect()
    cursor = conn.cursor()

    try:
        cursor.execute("""
        INSERT INTO patients (name, document, age, phone, eps)
        VALUES (?, ?, ?, ?, ?)
        """, (name, document, age, phone, eps))

        conn.commit()
        return True

    except:
        return False

    finally:
        conn.close()


def list_patients():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patients")
    rows = cursor.fetchall()

    conn.close()
    return rows


def search_patient(document):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM patients WHERE document = ?",
        (document,)
    )

    patient = cursor.fetchone()

    conn.close()
    return patient


def update_patient(document, phone, eps):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    UPDATE patients
    SET phone = ?, eps = ?
    WHERE document = ?
    """, (phone, eps, document))

    conn.commit()
    conn.close()


def delete_patient(document):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM patients WHERE document = ?",
        (document,)
    )

    conn.commit()
    conn.close()
  
def count_patients():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM patients")
    total = cursor.fetchone()[0]

    conn.close()
    return total


def last_patient():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM patients
        ORDER BY id DESC
        LIMIT 1
    """)

    patient = cursor.fetchone()

    conn.close()
    return patient


def patients_over_age(age):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT * FROM patients
        WHERE age > ?
    """, (age,))

    rows = cursor.fetchall()

    conn.close()
    return rows


def count_by_eps(eps):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) FROM patients
        WHERE lower(eps) = lower(?)
    """, (eps,))

    total = cursor.fetchone()[0]

    conn.close()
    return total
  
