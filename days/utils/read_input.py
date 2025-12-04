def read_input(path: str) -> list[str]:
    with open(path, "r") as fr:
        return fr.readlines()
