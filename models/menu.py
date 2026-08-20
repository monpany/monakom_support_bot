from dataclasses import dataclass, field


@dataclass
class MenuItem:
    id: str
    name: str
    description: str = ""
    price: float = 0.0


@dataclass
class Menu:
    items: list[MenuItem] = field(default_factory=list)

    def add_item(self, item: MenuItem) -> None:
        self.items.append(item)

    def get_item(self, item_id: str) -> MenuItem | None:
        for item in self.items:
            if item.id == item_id:
                return item
        return None
