import xmlrpc.client
from getpass import getpass

url = "http://localhost:8069"
db = "miempresa"
username = input("Usuario: ")
password = getpass("Contraseña: ")

common = xmlrpc.client.ServerProxy("{}/xmlrpc/2/common".format(url))
print(common.version())

uid = common.authenticate(db, username, password, {})
if not uid:
    print("Usuario o contraseña incorrectos")
else:
    print("Conexión correcta, tu uid es", uid)

    models = xmlrpc.client.ServerProxy("{}/xmlrpc/2/object".format(url))

    total = models.execute_kw(
        db, uid, password, "estate.property", "search_count", [[]]
    )
    print("Propiedades en total:", total)

    total_accepted = models.execute_kw(
        db,
        uid,
        password,
        "estate.property",
        "search_count",
        [[["state", "=", "offer_accepted"]]],
    )
    print("Propiedades con ofertas aceptadas:", total_accepted)

    props = models.execute_kw(
        db,
        uid,
        password,
        "estate.property",
        "search_read",
        [[]],
        {"fields": ["name", "expected_price", "state"], "limit": 5},
    )
    for p in props:
        print(p["name"], "-", p["expected_price"], "-", p["state"])

    nueva = models.execute_kw(
        db,
        uid,
        password,
        "estate.property",
        "create",
        [{"name": "Casa API", "expected_price": 5}],
    )
    print("Propiedad creada con id:", nueva)

    models.execute_kw(
        db,
        uid,
        password,
        "estate.property",
        "write",
        [[nueva], {"expected_price": 1500}],
    )

    datos = models.execute_kw(
        db,
        uid,
        password,
        "estate.property",
        "read",
        [[nueva]],
        {"fields": ["name", "expected_price", "state"]},
    )
    print(datos)
