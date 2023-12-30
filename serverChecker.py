import socket  # Library for network connections


def is_running(site):
    """Attempt to connect to the server at the specified site using a socket.
       Returns True if the connection is successful, False otherwise."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Set a 10-second timeout for the connection attempt
        sock.settimeout(10)
        # Attempt to connect to the server on port 80 (HTTP)
        sock.connect((site, 80))
        return True  # Connection was successful
    except:
        return False  # Connection failed


if __name__ == "__main__":
    while True:
        site = input(
            'Enter the full website address to check (e.g., example.com): ')
        if is_running(site):
            print(f"{site} is running!")  # Server is reachable
        else:
            # Server is not reachable
            print(f'There is a problem with {site}!')

        # Prompt to check another website
        if input("Would you like to check another website (Y/N)? ").lower() == 'n':
            break  # Exit the loop if the user does not want to continue
