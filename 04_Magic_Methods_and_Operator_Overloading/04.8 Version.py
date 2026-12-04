from functools import total_ordering


@total_ordering
class Version:
    """Версія програми."""

    def __init__(self, version):
        if not isinstance(version, str) or not version:
            raise ValueError("Версія має бути рядком")

        parts = version.split(".")

        for part in parts:
            if not part.isdigit():
                raise ValueError("Неправильний формат версії")

        self.parts = tuple(int(part) for part in parts)

    def __str__(self):
        return ".".join(str(part) for part in self.parts)

    def __repr__(self):
        return f"Version('{self}')"

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        length = max(len(self.parts), len(other.parts))

        a = self.parts + (0,) * (length - len(self.parts))
        b = other.parts + (0,) * (length - len(other.parts))

        return a == b

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        length = max(len(self.parts), len(other.parts))

        a = self.parts + (0,) * (length - len(self.parts))
        b = other.parts + (0,) * (length - len(other.parts))

        return a < b

    def __hash__(self):
        parts = list(self.parts)

        while len(parts) > 1 and parts[-1] == 0:
            parts.pop()

        return hash(tuple(parts))


if __name__ == "__main__":
    versions = [
        Version("1.2.9"),
        Version("1.2.10"),
        Version("1.1.5")
    ]

    print("Версії:")

    for version in sorted(versions):
        print(version)

    print(Version("1.2.10") > Version("1.2.9"))
