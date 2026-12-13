def ip_statuses(path: str = "logs.txt") -> tuple[dict[str, int], set[str]]:
    with open(path, "r", encoding="UTF-8") as file:
        data = file.read().strip()

    data = [i.split() for i in data.splitlines()]
    ips_statuses = [(ip.strip("[]"), int(status.strip("[]"))) for ip, status in data]
    unique_ips = set()

    result = {}
    for ip, status in ips_statuses:
        unique_ips.add(ip)
        result.setdefault(ip, 0)
        if status == 200:
            result[ip] += 1

    return result, unique_ips


if __name__ == "__main__":
    requests, unique = ip_statuses()
    print("Словарь запросов:")
    for i in requests.items():
        print(*i, sep=": ")

    print("\nУникальные ip адреса:")
    for i in unique:
        print(i)
