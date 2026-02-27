from broadcast.broadcast import try_download_broadcast


def main() -> None:
    while True:
        url = input("What is the broadcast URL? ")
        try_download_broadcast(url)
        print("\n")


if __name__ == "__main__":
    main()
