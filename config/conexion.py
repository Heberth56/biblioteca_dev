import psycopg2

def get_connection():
    return psycopg2.connect(
        host="dpg-d5v86dkoud1c738b2r1g-a.oregon-postgres.render.com",
        database="biblioteca_dev_xov0",
        user="biblioteca_dev_xov0_user",
        password="SNd0BoHwXINa6bOrzoBSqV1WImvri9xX"
    )
