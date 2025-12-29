def archive_crisis_handler(filename, mode="r"):
    is_routine = (filename == "standard_archive.txt")

    if is_routine:
        print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
    else:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")

    try:
        with open(filename, mode) as vault:
            content = vault.read()
            print(f"SUCCESS: Archive recovered - {content}")
            print("STATUS: Normal operations resumed")
    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")

    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained\n")

    except Exception as error:
        print(f"RESPONSE: Unexpected system anomaly - {error}")
        print("STATUS: Crisis handled, integrity checked\n")


def main():
    print("=== CYBER ARCHIVES - CRISIS RESPONSE SYSTEM ===\n")

    archive_crisis_handler("lost_archive.txt")

    archive_crisis_handler("classified_vault.txt")

    archive_crisis_handler("standard_archive.txt")

    print("\nAll crisis scenarios handled successfully. Archives secure.")


if __name__ == "__main__":
    main()
