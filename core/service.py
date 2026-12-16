from core.models import Item
from decimal import Decimal
def price_byn(item:Item) -> Decimal:
    return  item.price_cny * item.pokursu
def pribyl(item:Item) -> Decimal:
    return item.wantcost - price_byn(item)
def profit_or_not(item:Item)-> tuple[Decimal,str]:
    cost = pribyl(item)
    if (cost <= Decimal("0")):
        return cost,"убыток"
    else:
        return cost,"профит есть"
def sold_or_not(item:Item) -> tuple [bool,str]:
    if item.sold == True:
        return item.sold,"вещь продана"
    else:
        return item.sold, "вещь не продана"
