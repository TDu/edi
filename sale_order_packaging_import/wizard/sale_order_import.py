# Copyright 2022 Camptocamp SA
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl.html)

from odoo import api, models


class SaleOrderImport(models.TransientModel):
    _inherit = "sale.order.import"

    @api.model
    def _prepare_create_order_line(
        self, product, uom, order, import_line, price_source
    ):
        vals = super()._prepare_create_order_line(
            product, uom, order, import_line, price_source
        )
        packaging_code = import_line["product"].get("barcode")
        if packaging_code:
            packaging = product.packaging_ids.filtered(
                lambda pack: pack.barcode == packaging_code
            )
            if packaging:
                vals["product_packaging"] = packaging.id
                vals["product_uom_qty"] = 0
                vals["product_packaging_qty"] = import_line["qty"]
        return vals

    def _prepare_exisiting_line_to_compare(self, order_line):
        vals = super()._prepare_exisiting_line_to_compare(order_line)
        if order_line.product_packaging:
            # vals["product_packaging"] = order_line.product_packaging.id
            # Not needed ?
            # vals["qty"] = order_line.product_packaging_qty
            pass
        return vals

    @api.model
    def _update_order_line_qty(self, oline, changes_dict):
        # TODO improve chatter message
        super()._update_order_line_qty(oline, changes_dict)
        # TODO product_pakcaging should be in changes_dict if needed
        # if oline.product_packaging:
        #     vals["product_uom_qty"] = 0
        return {"product_uom_qty": changes_dict["qty"][1]}
