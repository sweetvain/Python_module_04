def recover_data():
    filename = "ancient_fragment.txt"

    print("=== CYBER ARCHIVES - DATA RECOVERY SYSTEM ===")

    print()

    try:
        vault = open(filename, "r")

        print("Accessing Storage Vault: " + filename)
        print("Connection established...")
        print()

        print("RECOVERED DATA:")

        content = vault.read()
        print(content)

        print()
        vault.close()
        print("Data recovery complete. Storage unit disconnected.")

    except FileNotFoundError:
        print("Error: Storage vault not found. Run data_generator.py first.")
    except Exception:
        print("CRITICAL SYSTEME ERROR")


if __name__ == "__main__":
    recover_data()
