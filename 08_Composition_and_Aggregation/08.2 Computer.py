class Component:
    """Компонент комп'ютера. Частина композиції Computer."""

    def __init__(self, name, characteristic, price):
        if price < 0:
            raise ValueError("Ціна не може бути від'ємною")

        self.name = name
        self.characteristic = characteristic
        self.price = price


class Computer:
    """Комп'ютер. Композиція: створює власні CPU, RAM і Disk."""

    def __init__(
        self,
        cpu_name,
        cpu_characteristic,
        cpu_price,
        ram_name,
        ram_characteristic,
        ram_price,
        disk_name,
        disk_characteristic,
        disk_price
    ):
        self.__cpu = Component(
            cpu_name, cpu_characteristic, cpu_price
        )

        self.__ram = Component(
            ram_name, ram_characteristic, ram_price
        )

        self.__disk = Component(
            disk_name, disk_characteristic, disk_price
        )

    def total_price(self):
        return (
            self.__cpu.price
            + self.__ram.price
            + self.__disk.price
        )

    def spec(self):
        return (
            f"Процесор: {self.__cpu.name}, "
            f"{self.__cpu.characteristic}\n"
            f"Оперативна пам'ять: {self.__ram.name}, "
            f"{self.__ram.characteristic}\n"
            f"Диск: {self.__disk.name}, "
            f"{self.__disk.characteristic}"
        )


if __name__ == "__main__":
    computer = Computer(
        "Intel Core i5", "3.5 GHz", 8000,
        "Kingston", "16 GB", 2000,
        "Samsung SSD", "1 TB", 3000
    )

    print(computer.spec())
    print("Загальна ціна:", computer.total_price(), "грн")
