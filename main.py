from dotenv import load_dotenv
import os

load_dotenv()

print("DEBUG:")
print("URI:", repr(os.getenv("NEO4J_URI")))
print("USER:", repr(os.getenv("NEO4J_USER")))
print("PASS:", repr(os.getenv("NEO4J_PASSWORD")))
print("--------------------")

from neo4j_connection import Neo4jConnection
# 🔌 Conectare la Neo4j
conn = Neo4jConnection(
   uri=os.getenv("NEO4J_URI"),
   user=os.getenv("NEO4J_USER"),
   pwd=os.getenv("NEO4J_PASSWORD")
)

def add_person_and_relationship():
    """
    Primește input dinamic de la user (simulând frontend-ul)
    și creează noduri și relații în Neo4j.
    """
    name = input("Nume persoană: ").strip()
    age = input("Vârstă: ").strip()
    friend_name = input("Cunoaște pe cineva? (lasă gol dacă nu): ").strip()

    if not name or not age.isdigit():
        print("Input invalid!")
        return
    
    # Convertim vârsta la int
    age = int(age)

    # 🔹 Creăm nodul dacă nu există deja
    conn.execute_query(
        """
        MERGE (p:Person {name: $name})
        ON CREATE SET p.age = $age
        """,
        parameters={"name": name, "age": age},
        fetch=False
    )

    print(f"✅ Persoana {name} a fost adăugată în graf!")

    # 🔹 Dacă userul a specificat un prieten, creăm relația
    if friend_name:
        conn.execute_query(
            """
            MATCH (a:Person {name: $name})
            MERGE (b:Person {name: $friend_name})
            MERGE (a)-[:KNOWS]->(b)
            """,
            parameters={"name": name, "friend_name": friend_name},
            fetch=False
        )
        print(f"🔗 {name} acum îl cunoaște pe {friend_name}!")

def show_social_graph():
    """Afișează toți oamenii și relațiile dintre ei."""
    result = conn.execute_query(
        """
        MATCH (a:Person)-[r:KNOWS]->(b:Person)
        RETURN a.name AS from, b.name AS to
        """
    )
    if not result:
        print("Graf gol — nicio relație încă.")
        return

    print("\n🌐 Relații în graf:")
    for r in result:
        print(f"  {r['from']} ➜ {r['to']}")

def show_all_people():
    """Afișează toate nodurile Person."""
    result = conn.execute_query(
        "MATCH (p:Person) RETURN p.name AS name, p.age AS age"
    )
    print("\n👥 Toți oamenii din graf:")
    for r in result:
        print(f"  - {r['name']} ({r['age']} ani)")


if __name__ == "__main__":
    while True:
        print("\n===== MENU =====")
        print("1️⃣  Adaugă persoană")
        print("2️⃣  Vezi toate persoanele")
        print("3️⃣  Vezi relațiile sociale")
        print("4️⃣  Ieși")
        choice = input("Alege opțiunea: ").strip()

        if choice == "1":
            add_person_and_relationship()
        elif choice == "2":
            show_all_people()
        elif choice == "3":
            show_social_graph()
        elif choice == "4":
            print("👋 La revedere!")
            break
        else:
            print("Opțiune invalidă!")

conn.close()
