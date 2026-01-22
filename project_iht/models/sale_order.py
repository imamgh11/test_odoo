from odoo import models, api, fields, _
from odoo.exceptions import ValidationError, UserError
import logging
_logger = logging.getLogger(__name__)



class Project(models.Model):
    _inherit = "sale.order"

    @api.depends('order_line.price_subtotal', 'order_line.price_tax', 'order_line.price_total')
    def _compute_amounts(self):
        """Compute the total amounts of the SO."""
        for order in self:
            order = order.with_company(order.company_id)
            order_lines = order.order_line.filtered(lambda x: not x.display_type)

            if order.company_id.tax_calculation_rounding_method == 'round_globally':
                tax_results = order.env['account.tax']._compute_taxes([
                    line._convert_to_tax_base_line_dict()
                    for line in order_lines
                ])
                totals = tax_results['totals']
                amount_untaxed = totals.get(order.currency_id, {}).get('amount_untaxed', 0.0)
                amount_tax = totals.get(order.currency_id, {}).get('amount_tax', 0.0)
            else:
                amount_untaxed = sum(order_lines.mapped('price_subtotal'))
                amount_tax = sum(order_lines.mapped('price_tax'))

                

            if amount_untaxed + amount_tax < 500000:
                raise ValidationError(_(
                    "Minimal order value adalah 500.000",
                ))

            else:
                order.amount_untaxed = amount_untaxed
                order.amount_tax = amount_tax
                order.amount_total = order.amount_untaxed + order.amount_tax

