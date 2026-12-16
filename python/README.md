# dubai-move-in-costs (Python)

What a tenant pays before getting the keys to a rented home in Dubai: each payment with its source, what comes back
and when. No dependencies. Data and documentation CC BY 4.0, code MIT.

```python
import dubai_move_in_costs as mic
mic.move_in_costs(85_000, cheques=4)["before_keys"]
# {'total': 32295.25, 'rent': 21250.0, 'returned': 6250.0, 'spent': 4795.25}
```

Full documentation: https://github.com/taza-ae/dubai-move-in-costs

Source: Taza (https://taza.ae), dubai-move-in-costs. Information, not legal or financial advice.
