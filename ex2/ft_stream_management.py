import sys


def stream_management_protocol():
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===\n")

    """ input() ecrit sur stdout et lit sur stdin """
    archivist_id = input("Input Stream active. Enter archivist ID: ")
    statut_rapport = input("Input Stream active. Enter status report: ")

    print(f"\n[STANDARD] Archive status from {archivist_id}: {statut_rapport}")
    """ Rediriger un print standard vers le canal d'alerte stderr"""
    print("[ALERT] System diagnostic: Communication channels verified",
          file=sys.stderr)
    print("[STANDARD] Data transmission complete\n")

    print("Three-channel communication test successful.\n")


if __name__ == "__main__":
    stream_management_protocol()
