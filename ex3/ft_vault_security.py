def vault_security_operations():
    classified_vault = "classified_data.txt"
    security_log = "security_protocols.txt"

    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===\n")

    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols")

    print("\nSECURE EXTRACTION:")

    try:
        with open(classified_vault, "r") as vault:
            content = vault.read()
            print(content)
    except FileNotFoundError:
        print(f"Error: File '{classified_vault}' not found. "
              "Run data_generator.py first.")

    print("\nSECURE PRESERVATION:")

    with open(security_log, "w") as vault:
        entry = "[CLASSIFIED] New security protocols archived\n"
        vault.write(entry)
        print(entry, end="")

    print("Vault automatically sealed upon completion")
    print("\nAll vault operations completed with maximum security.")


if __name__ == "__main__":
    vault_security_operations()
