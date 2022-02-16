# Copyright 2022 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

from odoo.tests.common import TransactionCase


class TestOrderLinePackagingImport(TransactionCase):
    def test_order_line_packaging_import(self):
        self.product = self.env.ref("product.product_delivery_02")
        self.pack = self.env["product.packaging"].create(
            {
                "name": "Pack Number One",
                "barcode": "PACK001",
                "product_id": self.product.id,
                "qty": 12,
            }
        )
        soio = self.env["sale.order.import"]
        parsed_order = {
            "partner": {"email": "deco.addict82@example.com"},
            "date": "2018-08-14",
            "order_ref": "TEST1242",
            "lines": [
                {
                    "product": {"barcode": "PACK001"},
                    "qty": 2,
                    "uom": {"unece_code": "C62"},
                }
            ],
            "chatter_msg": [],
            "doc_type": "rfq",
        }
        order = soio.create_order(parsed_order, "pricelist")
        line = order.order_line[0]
        self.assertEqual(line.product_packaging, self.pack)
        self.assertEqual(line.product_packaging_qty, 2)
        self.assertEqual(line.product_uom_qty, 2 * 12)
        # Now update the order
        parsed_order_up = {
            "partner": {"email": "agrolait@yourcompany.example.com"},
            "date": "2018-08-14",
            "order_ref": "TEST1242",
            "lines": [
                {
                    "product": {"barcode": "PACK001"},
                    "qty": 3,
                    "uom": {"unece_code": "C62"},
                },
            ],
            "chatter_msg": [],
            "doc_type": "rfq",
        }
        soio.update_order_lines(parsed_order_up, order, "pricelist")
        self.assertEqual(int(order.order_line[0].product_uom_qty), 3 * 12)
