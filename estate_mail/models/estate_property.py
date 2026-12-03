from odoo import models, fields


class EstateProperty(models.Model):
    _name = "estate.property"
    _inherit = ["estate.property", "mail.thread"]

    state = fields.Selection(tracking=True)
    expected_price = fields.Float(tracking=True)
    salesperson_ids = fields.Many2one(tracking=True)


def action_cancel(self):
    result = super().action_cancel()
    for record in self:
        record.message_post(
            body="Propiedad cancelada. Ofertas rechazadas: %s" % len(record.offer_ids)
        )
    return result
