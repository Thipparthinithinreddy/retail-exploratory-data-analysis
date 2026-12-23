# Data

The original dataset was not included in the project report and is not
committed here. Place the orders CSV at `data/orders.csv` with these
columns (common retail-export aliases are mapped automatically):

- `cust_id` — customer ID
- `country` — customer country
- `invoice_num` — invoice / order number
- `invoice_date` — invoice date
- `amount_spent` — amount spent (or `Quantity` + `UnitPrice`, from which
  it is derived)

Do not commit large or personal datasets to GitHub; link to the public
source instead once it is identified.
