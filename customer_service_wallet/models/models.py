from odoo import models, fields, api

class ServiceWalletTransaction(models.Model):
    _name = 'service.wallet.transaction'
    _description = 'Service Wallet Transaction'
    _order = 'create_date desc'

    partner_id = fields.Many2one('res.partner', string='Customer', required=True, ondelete='cascade')
    hours = fields.Float(string='Hours', required=True)
    description = fields.Char(string='Description', required=True)
    source_document = fields.Char(string='Source Document')

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    is_prepaid_pack = fields.Boolean(string='Is Prepaid Support Pack')
    pack_hours = fields.Float(string='Pack Hours')

class ResPartner(models.Model):
    _inherit = 'res.partner'

    wallet_transaction_ids = fields.One2many('service.wallet.transaction', 'partner_id')
    remaining_support_hours = fields.Float(
        string='Total Remaining Hours',
        compute='_compute_remaining_support_hours',
        store=False
    )

    @api.depends('wallet_transaction_ids.hours')
    def _compute_remaining_support_hours(self):
        for partner in self:
            partner.remaining_support_hours = sum(partner.wallet_transaction_ids.mapped('hours'))

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_confirm(self):
        res = super(SaleOrder, self).action_confirm()
        for order in self:
            for line in order.order_line:
                if line.product_id.is_prepaid_pack and line.product_id.pack_hours > 0:
                    total_hours = line.product_id.pack_hours * line.product_uom_qty
                    self.env['service.wallet.transaction'].create({
                        'partner_id': order.partner_id.id,
                        'hours': total_hours,
                        'description': f'Purchased Pack: {order.name}',
                        'source_document': order.name,
                    })
        return res
