from dataclasses import dataclass
from decimal import Decimal
# чтобы без инит
@dataclass
class Item:

    price_cny: Decimal
    name: str
    pokursu: Decimal
    wantcost: Decimal
    sold: bool = False
    id: int = 0
