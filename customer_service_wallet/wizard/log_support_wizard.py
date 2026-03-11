from odoo import models, fields, api, _
from odoo.exceptions import ValidationError


class LogSupportWizard(models.TransientModel):
    _name = 'log.support.wizard'
    _description = 'Log Support Hours'

    partner_id = fields.Many2one('res.partner', string='Customer', required=True)
    description = fields.Text(string='Description', required=True)
    hours_spent = fields.Float(string='Hours Spent', required=True)

    def action_log_support(self):
        self.ensure_one()
        if self.hours_spent <= 0:
            raise ValidationError(_("Hours spent must be positive."))

        if self.partner_id.remaining_support_hours < self.hours_spent:
            raise ValidationError(
                _("Insufficient balance! Customer only has %s hours.") % self.partner_id.remaining_support_hours)

        self.env['service.wallet.transaction'].create({
            'partner_id': self.partner_id.id,
            'hours': -self.hours_spent,
            'description': self.description,
            'source_document': 'Manual Support Log',
        })
        return {
            'name': _('Wallet Transactions'),
            'type': 'ir.actions.act_window',
            'res_model': 'service.wallet.transaction',
            'view_mode': 'tree',
            'domain': [('partner_id', '=', self.partner_id.id)],
            'context': {'create': False, 'edit': False},
        }
