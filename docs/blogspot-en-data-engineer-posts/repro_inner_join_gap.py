"""Reproduce the Medium finding in CODE_REVIEW.md against a minimal DuckDB
database that mirrors int_order_amounts.sql's inner join, to confirm (not
assume) that an order with zero order items disappears from the model's
output rather than appearing with a zero or an error.
"""

import duckdb

con = duckdb.connect(":memory:")

con.execute("""
    create table stg_orders as
    select * from (values
        ('O1', 'C1', 'completed', TIMESTAMP '2026-08-01 00:00:00', TIMESTAMP '2026-08-01 00:00:00'),
        ('O2', 'C2', 'completed', TIMESTAMP '2026-08-02 00:00:00', TIMESTAMP '2026-08-02 00:00:00')
    ) as t(order_id, customer_id, order_status, ordered_at, updated_at)
""")

# O2 intentionally has no matching row here -- e.g. its order items
# failed to ingest, or arrived later than the order itself.
con.execute("""
    create table stg_order_items as
    select * from (values
        ('OI1', 'O1', 2, 10.00, 0.00, 20.00)
    ) as t(order_item_id, order_id, quantity, list_price, discount_amount, item_net_amount)
""")

result = con.execute("""
    select
      o.order_id,
      o.customer_id,
      o.order_status,
      o.ordered_at,
      o.updated_at,
      cast(sum(i.quantity * i.list_price) as decimal(18, 2)) as gross_product_amount,
      cast(sum(i.discount_amount) as decimal(18, 2)) as discount_amount,
      cast(sum(i.item_net_amount) as decimal(18, 2)) as ordered_net_amount
    from stg_orders o
    join stg_order_items i using (order_id)
    group by 1, 2, 3, 4, 5
""").fetchall()

print("Rows in stg_orders:", con.execute("select count(*) from stg_orders").fetchone()[0])
print("Rows out of int_order_amounts-equivalent query:", len(result))
print("Order IDs in output:", [row[0] for row in result])
