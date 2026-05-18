# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import date

class CrmLead(models.Model):
    _inherit = 'crm.lead'

    x_lead_category = fields.Selection([
        ('residencial', 'Residencial'),
        ('empresarial', 'Empresarial'),
        ('gubernamental', 'Gubernamental')
    ], string='Categoría del Lead', default='residencial')
    
    x_delivery_deadline = fields.Date(string='Fecha Límite de Entrega')
    x_approved_by = fields.Many2one('res.users', string='Aprobado por', readonly=True, tracking=True)
    x_approved_date = fields.Date(string='Fecha de Aprobación', readonly=True, tracking=True)
    
    x_duration_since_approved = fields.Integer(
        string='Días desde Aprobación',
        compute='_compute_x_duration_since_approved',
        store=False
    )
    
    x_installation_required = fields.Boolean(string='Requiere Instalación', default=False)
    x_installation_date = fields.Date(string='Fecha de Instalación')
    x_contract_reference = fields.Char(string='Referencia de Contrato')
    x_support_required = fields.Boolean(string='Requiere Soporte Postventa', default=False)

    @api.depends('x_approved_date')
    def _compute_x_duration_since_approved(self):
        """ Calcula los días transcurridos desde la fecha de aprobación hasta hoy """
        today = fields.Date.today()
        for lead in self:
            if lead.x_approved_date:
                delta = today - lead.x_approved_date
                lead.x_duration_since_approved = max(0, delta.days)
            else:
                lead.x_duration_since_approved = 0

    def action_approve_lead(self):
        """ Registra el usuario actual y la fecha de aprobación, y setea el deadline """
        for lead in self:
            lead.write({
                'x_approved_by': self.env.user.id,
                'x_approved_date': fields.Date.today(),
                'x_delivery_deadline': fields.Date.today(),  # Según requerimiento explícito del PDF
            })