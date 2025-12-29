def archive_creation():
    filename = "new_discovery.txt"

    print("=== CYBER ARCHIVES - PRESERVATION SYSTEM ===")

    print()

    print("Initializing new storage unit: " + filename)

    try:
        vault = open(filename, "w")
        print("Storage unit created successfully...")
        print()
        print("Inscribing preservation data...")

        entry1 = "[ENTRY 001] New quantum algorithm discovered"
        entry2 = "[ENTRY 002] Efficiency increased by 347%"
        entry3 = "[ENTRY 003] Archived by Data Archivist trainee"

        vault.write(entry1 + "\n")
        vault.write(entry2 + "\n")
        vault.write(entry3)

        print(entry1)
        print(entry2)
        print(entry3)

        vault.close()
        print()
        print("Data inscription complete. Storage unit sealed.")
        print("Archive '" + filename + "' ready for long-term preservation.")

    except Exception:
        print("CRITICAL ERROR: Failed to initialize storage unit.")


if __name__ == "__main__":
    archive_creation()
